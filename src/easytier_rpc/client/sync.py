"""
同步 RPC 客户端

基于同步隧道的 RPC 客户端实现。
"""

import logging
import time
from typing import Tuple, Optional

from easytier_rpc.client.base import RpcClientBase
from easytier_rpc.transport import SyncTcpTunnel, SyncTcpConnector
from easytier_rpc.protocol.packet import ZCPacket
from easytier_rpc.protocol.merger import PacketMerger
from easytier_rpc.protocol.types import PeerId
from easytier_rpc.errors.exceptions import ConnectionClosedError, RpcTimeoutError, PacketMergeError
from easytier_rpc.proto import RpcPacket

logger = logging.getLogger(__name__)


class SyncRpcClient(RpcClientBase):
    """
    同步 RPC 客户端
    
    使用同步 Tunnel 进行阻塞式 RPC 调用。
    """
    
    def __init__(
        self,
        connector: Optional[SyncTcpConnector] = None,
        timeout_ms: int = 5000,
        compression_enabled: bool = False
    ):
        """
        初始化同步 RPC 客户端
        
        Args:
            connector: 隧道连接器，默认使用 SyncTcpConnector
            timeout_ms: 默认超时时间（毫秒）
            compression_enabled: 是否启用压缩
        """
        super().__init__(timeout_ms, compression_enabled)
        self._connector = connector or SyncTcpConnector()
        self._tunnel: Optional[SyncTcpTunnel] = None
        self._merger = PacketMerger()
    
    def connect(self, addr: Tuple[str, int]) -> None:
        """
        建立同步 RPC 连接
        
        Args:
            addr: 目标地址 (host, port)
        """
        self._tunnel = self._connector.connect(addr)
        logger.info(f"已连接到 {addr[0]}:{addr[1]}")
    
    def call(
        self,
        peer_id: PeerId,
        service_name: str,
        method_index: int,
        data: bytes,
        timeout_ms: Optional[int] = None
    ) -> bytes:
        """
        同步调用 RPC 方法
        
        Args:
            peer_id: 目标节点 ID
            service_name: 服务名称
            method_index: 方法索引（从 1 开始）
            data: 请求数据（Protobuf 序列化）
            timeout_ms: 超时时间（毫秒）
            
        Returns:
            响应数据（Protobuf 序列化）
            
        Raises:
            ConnectionClosedError: 连接已关闭
            RpcTimeoutError: 调用超时
            RpcError: RPC 错误
        """
        if not self._tunnel or not self._tunnel.connected:
            raise ConnectionClosedError("未连接，请先调用 connect()")
        
        if not self._validate_method_index(method_index):
            raise ValueError(f"无效的方法索引: {method_index}，方法索引从 1 开始")
        
        # 使用默认超时或指定超时
        actual_timeout_ms = timeout_ms or self._timeout_ms
        timeout_seconds = actual_timeout_ms / 1000.0
        
        # 构建请求
        zc_packet = self._build_request_packet(
            peer_id, service_name, method_index, data, actual_timeout_ms
        )
        
        # 发送请求
        self._tunnel.send(zc_packet.encode())
        
        # 循环接收分片响应
        start_time = time.monotonic()
        merged_packet = None
        transaction_id = zc_packet.rpc_packet.transaction_id
        
        while merged_packet is None:
            # 计算剩余超时时间
            elapsed = time.monotonic() - start_time
            remaining = timeout_seconds - elapsed
            if remaining <= 0:
                raise RpcTimeoutError(
                    f"分片接收超时 (transaction_id={transaction_id})",
                    actual_timeout_ms
                )
            
            # 接收数据包
            response_data = self._tunnel.recv(remaining)
            
            # 解析响应
            zc_response = ZCPacket.decode(response_data)
            rpc_packet = zc_response.rpc_packet
            
            # 合并分片
            merged_packet = self._merger.feed(rpc_packet)
        
        return self._parse_response(merged_packet)
    
    def close(self) -> None:
        """
        关闭连接
        """
        if self._tunnel:
            self._tunnel.close()
            self._tunnel = None
        self._merger.clear()
        logger.info("连接已关闭")
    
    def __enter__(self) -> 'SyncRpcClient':
        """进入上下文"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb) -> bool:
        """退出上下文，自动关闭连接"""
        self.close()
        return False