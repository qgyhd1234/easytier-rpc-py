"""
异步 RPC 客户端

基于异步隧道的 RPC 客户端实现。
"""

import asyncio
import logging
import time
from typing import Tuple, Optional, Dict

from easytier_rpc.client.base import RpcClientBase
from easytier_rpc.transport import AsyncTcpTunnel, AsyncTcpConnector
from easytier_rpc.protocol.packet import ZCPacket
from easytier_rpc.protocol.merger import PacketMerger
from easytier_rpc.protocol.types import PeerId, RpcTransactId
from easytier_rpc.errors.exceptions import ConnectionClosedError, RpcTimeoutError, RpcError
from easytier_rpc.proto import RpcPacket

logger = logging.getLogger(__name__)


class AsyncRpcClient(RpcClientBase):
    """
    异步 RPC 客户端
    
    使用异步 Tunnel 进行非阻塞 RPC 调用。
    支持并发请求和后台接收循环。
    """
    
    def __init__(
        self,
        connector: Optional[AsyncTcpConnector] = None,
        timeout_ms: int = 5000,
        compression_enabled: bool = False
    ):
        """
        初始化异步 RPC 客户端
        
        Args:
            connector: 隧道连接器，默认使用 AsyncTcpConnector
            timeout_ms: 默认超时时间（毫秒）
            compression_enabled: 是否启用压缩
        """
        super().__init__(timeout_ms, compression_enabled)
        self._connector = connector or AsyncTcpConnector()
        self._tunnel: Optional[AsyncTcpTunnel] = None
        self._inflight_requests: Dict[RpcTransactId, Tuple[asyncio.Future, PacketMerger, float]] = {}
        self._recv_task: Optional[asyncio.Task] = None
    
    async def connect(self, addr: Tuple[str, int]) -> None:
        """
        异步建立 RPC 连接
        
        Args:
            addr: 目标地址 (host, port)
        """
        self._tunnel = await self._connector.connect(addr)
        
        # 启动后台接收循环
        self._recv_task = asyncio.create_task(self._recv_loop())
        
        logger.info(f"已异步连接到 {addr[0]}:{addr[1]}")
    
    async def call(
        self,
        peer_id: PeerId,
        service_name: str,
        method_index: int,
        data: bytes,
        timeout_ms: Optional[int] = None
    ) -> bytes:
        """
        异步调用 RPC 方法
        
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
        
        # 构建请求（获取事务 ID）
        zc_packet = self._build_request_packet(
            peer_id, service_name, method_index, data, actual_timeout_ms
        )
        transaction_id = zc_packet.rpc_packet.transaction_id
        
        # 创建 Future 用于等待响应
        result_future = asyncio.Future()
        merger = PacketMerger()
        self._inflight_requests[transaction_id] = (result_future, merger, time.time())
        
        # 发送请求
        await self._tunnel.send(zc_packet.encode())
        
        # 等待响应
        try:
            return await asyncio.wait_for(result_future, timeout=actual_timeout_ms / 1000.0)
        except asyncio.TimeoutError:
            # 清理超时的请求
            if transaction_id in self._inflight_requests:
                del self._inflight_requests[transaction_id]
            raise RpcTimeoutError(f"RPC 调用超时 ({actual_timeout_ms}ms)", actual_timeout_ms)
    
    async def _recv_loop(self) -> None:
        """
        后台接收循环
        
        持续接收响应数据包并分发到对应的请求 Future。
        """
        while self._tunnel and self._tunnel.connected:
            try:
                response_data = await self._tunnel.recv()
                zc_response = ZCPacket.decode(response_data)
                rpc_packet = zc_response.rpc_packet
                
                if not rpc_packet.is_request:
                    await self._handle_response(rpc_packet)
                    
            except ConnectionClosedError:
                logger.info("连接已关闭，退出接收循环")
                self._tunnel = None
                break
            except Exception as e:
                logger.error(f"接收循环错误: {e}")
                continue
    
    async def _handle_response(self, packet: RpcPacket) -> None:
        """
        处理响应数据包
        
        Args:
            packet: RpcPacket 实例
        """
        transaction_id = packet.transaction_id
        
        if transaction_id not in self._inflight_requests:
            logger.warning(f"未找到事务 ID: {transaction_id}")
            return
        
        result_future, merger, start_time = self._inflight_requests[transaction_id]
        
        # 使用合并器处理分片
        merged_packet = merger.feed(packet)
        
        if merged_packet is None:
            # 等待更多分片
            return
        
        try:
            # 解析响应
            response = self._parse_response(merged_packet)
            result_future.set_result(response)
        except Exception as e:
            result_future.set_exception(e)
        
        # 清理完成的事务
        del self._inflight_requests[transaction_id]
    
    async def close(self) -> None:
        """
        异步关闭连接
        """
        # 取消接收任务
        if self._recv_task:
            self._recv_task.cancel()
            try:
                await self._recv_task
            except asyncio.CancelledError:
                pass
            self._recv_task = None
        
        # 关闭隧道
        if self._tunnel:
            await self._tunnel.close()
            self._tunnel = None
        
        # 清理所有未完成的请求
        for transaction_id, (future, merger, _) in self._inflight_requests.items():
            future.set_exception(ConnectionClosedError("连接已关闭"))
        self._inflight_requests.clear()
        
        logger.info("连接已关闭")
    
    async def __aenter__(self) -> 'AsyncRpcClient':
        """进入异步上下文"""
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb) -> bool:
        """退出异步上下文，自动关闭连接"""
        await self.close()
        return False