"""
RPC 客户端基类

定义 RPC 客户端的抽象接口和共享逻辑。
"""

import logging
from abc import ABC, abstractmethod
from typing import Tuple, Optional, TYPE_CHECKING

from easytier_rpc.protocol.packet import ZCPacket
from easytier_rpc.protocol.headers import TCPTunnelHeader, PeerManagerHeader
from easytier_rpc.protocol.types import PacketType, PeerId, RpcTransactId
from easytier_rpc.protocol.merger import PacketMerger
from easytier_rpc.protocol.compression import CompressionHandler, CompressionAlgo
from easytier_rpc.errors.exceptions import (
    ConnectionClosedError,
    RpcError,
    RpcTimeoutError,
)
from easytier_rpc.errors.handler import ErrorHandler
from easytier_rpc.proto import (
    RpcPacket,
    RpcRequest,
    RpcResponse,
    CompressionAlgoPb,
)

if TYPE_CHECKING:
    from easytier_rpc.transport import SyncTunnel, AsyncTunnel

logger = logging.getLogger(__name__)


class RpcClientBase(ABC):
    """
    RPC 客户端抽象基类
    
    定义 RPC 调用的核心接口，提供共享的数据包构建和响应解析逻辑。
    """
    
    def __init__(
        self,
        timeout_ms: int = 5000,
        compression_enabled: bool = False,
        compression_algo: CompressionAlgo = CompressionAlgo.Zstd
    ):
        """
        初始化 RPC 客户端
        
        Args:
            timeout_ms: 默认超时时间（毫秒）
            compression_enabled: 是否启用压缩
            compression_algo: 压缩算法
        """
        self._transaction_id = 0
        self._timeout_ms = timeout_ms
        self._compression_handler = CompressionHandler(compression_algo)
        self._compression_enabled = compression_enabled
        self._tunnel: Optional[Tuple['SyncTunnel', 'AsyncTunnel']] = None
    
    @property
    def transaction_id(self) -> RpcTransactId:
        """
        获取下一个事务 ID
        
        Returns:
            新的事务 ID
        """
        self._transaction_id += 1
        return self._transaction_id
    
    @property
    def connected(self) -> bool:
        """连接状态"""
        return self._tunnel is not None and self._tunnel.connected
    
    @abstractmethod
    def connect(self, addr: Tuple[str, int]) -> None:
        """
        建立 RPC 连接
        
        Args:
            addr: 目标地址 (host, port)
        """
        pass
    
    @abstractmethod
    def call(
        self,
        peer_id: PeerId,
        service_name: str,
        method_index: int,
        data: bytes,
        timeout_ms: Optional[int] = None
    ) -> bytes:
        """
        调用 RPC 方法
        
        Args:
            peer_id: 目标节点 ID
            service_name: 服务名称
            method_index: 方法索引（从 1 开始）
            data: 请求数据（Protobuf 序列化）
            timeout_ms: 超时时间（毫秒）
            
        Returns:
            响应数据（Protobuf 序列化）
        """
        pass
    
    @abstractmethod
    def close(self) -> None:
        """
        关闭连接
        """
        pass
    
    def _build_request_packet(
        self,
        peer_id: PeerId,
        service_name: str,
        method_index: int,
        data: bytes,
        timeout_ms: int
    ) -> ZCPacket:
        """
        构建请求数据包
        
        Args:
            peer_id: 目标节点 ID
            service_name: 服务名称
            method_index: 方法索引
            data: 请求数据
            timeout_ms: 超时时间
            
        Returns:
            ZCPacket 实例
        """
        # 获取事务 ID
        transaction_id = self.transaction_id
        
        # 包装 RpcRequest
        rpc_request = RpcRequest()
        rpc_request.request = data
        rpc_request.timeout_ms = timeout_ms
        
        # 处理压缩
        request_body = rpc_request.SerializeToString()
        compression_algo = getattr(CompressionAlgoPb, 'None')
        
        if self._compression_enabled and self._compression_handler.available:
            request_body = self._compression_handler.compress(request_body)
            compression_algo = self._compression_handler.get_algo()
        
        # 构建 RpcPacket
        rpc_packet = RpcPacket()
        rpc_packet.from_peer = 1  # 客户端 peer_id 固定为 1
        rpc_packet.to_peer = peer_id
        rpc_packet.transaction_id = transaction_id
        rpc_packet.descriptor.domain_name = ""
        rpc_packet.descriptor.proto_name = service_name
        rpc_packet.descriptor.service_name = service_name
        rpc_packet.descriptor.method_index = method_index
        rpc_packet.body = request_body
        rpc_packet.is_request = True
        rpc_packet.total_pieces = 1
        rpc_packet.piece_idx = 0
        rpc_packet.trace_id = transaction_id
        rpc_packet.compression_info.algo = compression_algo
        rpc_packet.compression_info.accepted_algo = self._compression_handler.get_accepted_algo()
        
        # 构建头部
        tunnel_header = TCPTunnelHeader(length=0)  # 在 encode 时计算
        peer_manager_header = PeerManagerHeader(
            from_peer_id=rpc_packet.from_peer,
            to_peer_id=rpc_packet.to_peer,
            packet_type=PacketType.RpcReq,
            flags=0,
            forward_counter=1,
            reserved=0,
            length=0  # 在 encode 时计算
        )
        
        return ZCPacket(
            tunnel_header=tunnel_header,
            peer_manager_header=peer_manager_header,
            rpc_packet=rpc_packet
        )
    
    def _parse_response(self, packet: RpcPacket) -> bytes:
        """
        解析响应数据包
        
        Args:
            packet: RpcPacket 实例
            
        Returns:
            响应数据
            
        Raises:
            RpcError: RPC 错误
        """
        # 处理压缩
        body = packet.body
        
        if packet.compression_info.algo != getattr(CompressionAlgoPb, 'None'):
            algo = CompressionHandler.algo_from_pb(packet.compression_info.algo)
            self._compression_handler._algo = algo
            body = self._compression_handler.decompress(body)
        
        # 解析 RpcResponse
        rpc_response = RpcResponse()
        rpc_response.ParseFromString(body)
        
        # 检查错误
        if ErrorHandler.has_error(rpc_response.error):
            raise ErrorHandler.parse_rpc_error(rpc_response.error)
        
        return rpc_response.response
    
    def _validate_method_index(self, method_index: int) -> bool:
        """
        验证方法索引
        
        Args:
            method_index: 方法索引
            
        Returns:
            True 如果有效
        """
        # 方法索引从 1 开始
        return method_index >= 1