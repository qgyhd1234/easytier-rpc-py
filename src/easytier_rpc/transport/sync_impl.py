"""
同步传输实现

基于标准 socket 模块的同步隧道实现。
"""

import socket
import logging
from typing import Tuple, Optional

from easytier_rpc.transport.base import SyncTunnel, SyncTunnelConnector
from easytier_rpc.errors.exceptions import ConnectionClosedError, ConnectionTimeoutError

logger = logging.getLogger(__name__)


class SyncTcpTunnel(SyncTunnel):
    """
    同步 TCP Tunnel 实现
    
    使用标准 socket 模块进行阻塞式数据传输。
    """
    
    def __init__(self, sock: socket.socket):
        """
        初始化同步隧道
        
        Args:
            sock: 已建立的 socket 连接
        """
        self._sock = sock
        self._connected = True
    
    def send(self, data: bytes) -> None:
        """
        发送数据
        
        使用 socket.sendall() 发送完整数据。
        
        Args:
            data: 待发送的字节数据
            
        Raises:
            ConnectionClosedError: 连接已关闭
        """
        if not self._connected or not self._sock:
            raise ConnectionClosedError("连接已关闭")
        
        try:
            self._sock.sendall(data)
        except socket.error as e:
            logger.error(f"发送数据失败: {e}")
            self._connected = False
            raise ConnectionClosedError(f"发送失败: {e}")
    
    def recv(self, timeout: Optional[float] = None) -> bytes:
        """
        接收数据
        
        首先读取 TCPTunnelHeader (4字节) 获取数据长度，
        然后读取完整的 PeerManagerHeader + RpcPacket 数据。
        
        Args:
            timeout: 接收超时时间（秒）
            
        Returns:
            完整的数据包字节（包含所有头部）
            
        Raises:
            ConnectionClosedError: 连接已关闭
            ConnectionTimeoutError: 接收超时
        """
        if not self._connected or not self._sock:
            raise ConnectionClosedError("连接已关闭")
        
        # 设置超时
        if timeout is not None:
            self._sock.settimeout(timeout)
        
        try:
            # 读取 TCPTunnelHeader (4 字节)
            tunnel_header_data = self._recv_exact(4)
            
            # 解析获取后续数据长度
            import struct
            length = struct.unpack('<I', tunnel_header_data)[0]
            
            # 读取剩余数据
            remaining_data = self._recv_exact(length)
            
            return tunnel_header_data + remaining_data
            
        except socket.timeout:
            raise ConnectionTimeoutError(f"接收超时 ({timeout}s)")
        except socket.error as e:
            logger.error(f"接收数据失败: {e}")
            self._connected = False
            raise ConnectionClosedError(f"接收失败: {e}")
    
    def _recv_exact(self, size: int) -> bytes:
        """
        精确接收指定字节数
        
        Args:
            size: 需要接收的字节数
            
        Returns:
            接收到的字节数据
            
        Raises:
            ConnectionClosedError: 连接已关闭
        """
        data = b''
        while len(data) < size:
            chunk = self._sock.recv(size - len(data))
            if not chunk:
                raise ConnectionClosedError("连接已关闭")
            data += chunk
        return data
    
    def close(self) -> None:
        """
        关闭连接
        
        安全关闭 socket 并清理状态。
        """
        if self._sock:
            try:
                self._sock.close()
            except Exception as e:
                logger.warning(f"关闭 socket 时出错: {e}")
            finally:
                self._sock = None
        self._connected = False
    
    @property
    def connected(self) -> bool:
        """连接状态"""
        return self._connected and self._sock is not None


class SyncTcpConnector(SyncTunnelConnector):
    """
    同步 TCP 连接器
    
    使用 socket 模块创建 TCP 连接。
    """
    
    def __init__(self, timeout: Optional[float] = None):
        """
        初始化连接器
        
        Args:
            timeout: 连接超时时间（秒）
        """
        self._timeout = timeout
    
    def connect(self, addr: Tuple[str, int]) -> SyncTcpTunnel:
        """
        建立 TCP 连接
        
        Args:
            addr: 目标地址 (host, port)
            
        Returns:
            SyncTcpTunnel 实例
            
        Raises:
            ConnectionError: 连接失败
        """
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        if self._timeout is not None:
            sock.settimeout(self._timeout)
        
        try:
            sock.connect(addr)
            logger.info(f"已连接到 {addr[0]}:{addr[1]}")
            return SyncTcpTunnel(sock)
        except socket.timeout:
            sock.close()
            raise ConnectionTimeoutError(f"连接超时: {addr}")
        except socket.error as e:
            sock.close()
            raise ConnectionClosedError(f"连接失败: {e}")