"""
异步传输实现

基于 asyncio 的异步隧道实现。
"""

import asyncio
import logging
import struct
from typing import Tuple, Optional

from easytier_rpc.transport.base import AsyncTunnel, AsyncTunnelConnector
from easytier_rpc.errors.exceptions import ConnectionClosedError, ConnectionTimeoutError

logger = logging.getLogger(__name__)


class AsyncTcpTunnel(AsyncTunnel):
    """
    异步 TCP Tunnel 实现
    
    使用 asyncio StreamReader/StreamWriter 进行异步数据传输。
    """
    
    def __init__(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter):
        """
        初始化异步隧道
        
        Args:
            reader: asyncio StreamReader
            writer: asyncio StreamWriter
        """
        self._reader = reader
        self._writer = writer
        self._connected = True
    
    async def send(self, data: bytes) -> None:
        """
        异步发送数据
        
        Args:
            data: 待发送的字节数据
            
        Raises:
            ConnectionClosedError: 连接已关闭
        """
        if not self._connected or not self._writer:
            raise ConnectionClosedError("连接已关闭")
        
        try:
            self._writer.write(data)
            await self._writer.drain()
        except Exception as e:
            logger.error(f"发送数据失败: {e}")
            self._connected = False
            raise ConnectionClosedError(f"发送失败: {e}")
    
    async def recv(self, timeout: Optional[float] = None) -> bytes:
        """
        异步接收数据
        
        Args:
            timeout: 接收超时时间（秒）
            
        Returns:
            完整的数据包字节
            
        Raises:
            ConnectionClosedError: 连接已关闭
            ConnectionTimeoutError: 接收超时
        """
        if not self._connected or not self._reader:
            raise ConnectionClosedError("连接已关闭")
        
        try:
            # 使用 asyncio.wait_for 处理超时
            if timeout is not None:
                return await asyncio.wait_for(self._recv_packet(), timeout)
            else:
                return await self._recv_packet()
                
        except asyncio.TimeoutError:
            raise ConnectionTimeoutError(f"接收超时 ({timeout}s)")
        except asyncio.IncompleteReadError as e:
            logger.error(f"数据不完整: {e}")
            self._connected = False
            raise ConnectionClosedError(f"数据不完整: {e}")
        except Exception as e:
            logger.error(f"接收数据失败: {e}")
            self._connected = False
            raise ConnectionClosedError(f"接收失败: {e}")
    
    async def _recv_packet(self) -> bytes:
        """
        接收完整数据包
        
        Returns:
            完整的数据包字节
        """
        # 读取 TCPTunnelHeader (4 字节)
        tunnel_header_data = await self._reader.readexactly(4)
        
        # 解析获取后续数据长度
        length = struct.unpack('<I', tunnel_header_data)[0]
        
        # 读取剩余数据
        remaining_data = await self._reader.readexactly(length)
        
        return tunnel_header_data + remaining_data
    
    async def close(self) -> None:
        """
        异步关闭连接
        """
        if self._writer:
            try:
                self._writer.close()
                await self._writer.wait_closed()
            except Exception as e:
                logger.warning(f"关闭 writer 时出错: {e}")
            finally:
                self._writer = None
                self._reader = None
        self._connected = False
    
    @property
    def connected(self) -> bool:
        """连接状态"""
        return self._connected and self._writer is not None


class AsyncTcpConnector(AsyncTunnelConnector):
    """
    异步 TCP 连接器
    
    使用 asyncio.open_connection 创建 TCP 连接。
    """
    
    def __init__(self, timeout: Optional[float] = None):
        """
        初始化连接器
        
        Args:
            timeout: 连接超时时间（秒）
        """
        self._timeout = timeout
    
    async def connect(self, addr: Tuple[str, int]) -> AsyncTcpTunnel:
        """
        异步建立 TCP 连接
        
        Args:
            addr: 目标地址 (host, port)
            
        Returns:
            AsyncTcpTunnel 实例
            
        Raises:
            ConnectionError: 连接失败
        """
        try:
            if self._timeout is not None:
                reader, writer = await asyncio.wait_for(
                    asyncio.open_connection(addr[0], addr[1]),
                    self._timeout
                )
            else:
                reader, writer = await asyncio.open_connection(addr[0], addr[1])
            
            logger.info(f"已异步连接到 {addr[0]}:{addr[1]}")
            return AsyncTcpTunnel(reader, writer)
            
        except asyncio.TimeoutError:
            raise ConnectionTimeoutError(f"连接超时: {addr}")
        except Exception as e:
            raise ConnectionClosedError(f"连接失败: {e}")