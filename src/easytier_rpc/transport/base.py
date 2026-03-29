"""
传输层抽象基类

定义同步和异步隧道的接口规范。
"""

from abc import ABC, abstractmethod
from typing import Tuple, Optional


class SyncTunnel(ABC):
    """
    同步隧道抽象基类
    
    定义阻塞式数据传输的基本接口。
    """
    
    @abstractmethod
    def send(self, data: bytes) -> None:
        """
        同步发送数据
        
        Args:
            data: 待发送的字节数据
            
        Raises:
            ConnectionClosedError: 连接已关闭
        """
        pass
    
    @abstractmethod
    def recv(self, timeout: Optional[float] = None) -> bytes:
        """
        同步接收数据
        
        Args:
            timeout: 接收超时时间（秒），None 表示无限等待
            
        Returns:
            接收到的字节数据
            
        Raises:
            ConnectionClosedError: 连接已关闭
            ConnectionTimeoutError: 接收超时
        """
        pass
    
    @abstractmethod
    def close(self) -> None:
        """
        关闭连接
        """
        pass
    
    @property
    @abstractmethod
    def connected(self) -> bool:
        """
        连接状态
        
        Returns:
            True 如果连接有效
        """
        pass
    
    def __enter__(self) -> 'SyncTunnel':
        """进入上下文"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb) -> bool:
        """退出上下文，自动关闭连接"""
        self.close()
        return False


class AsyncTunnel(ABC):
    """
    异步隧道抽象基类
    
    定义异步数据传输的基本接口。
    """
    
    @abstractmethod
    async def send(self, data: bytes) -> None:
        """
        异步发送数据
        
        Args:
            data: 待发送的字节数据
            
        Raises:
            ConnectionClosedError: 连接已关闭
        """
        pass
    
    @abstractmethod
    async def recv(self, timeout: Optional[float] = None) -> bytes:
        """
        异步接收数据
        
        Args:
            timeout: 接收超时时间（秒），None 表示无限等待
            
        Returns:
            接收到的字节数据
            
        Raises:
            ConnectionClosedError: 连接已关闭
            ConnectionTimeoutError: 接收超时
        """
        pass
    
    @abstractmethod
    async def close(self) -> None:
        """
        异步关闭连接
        """
        pass
    
    @property
    @abstractmethod
    def connected(self) -> bool:
        """
        连接状态
        
        Returns:
            True 如果连接有效
        """
        pass
    
    async def __aenter__(self) -> 'AsyncTunnel':
        """进入异步上下文"""
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb) -> bool:
        """退出异步上下文，自动关闭连接"""
        await self.close()
        return False


class SyncTunnelConnector(ABC):
    """
    同步隧道连接器抽象基类
    
    定义创建同步隧道连接的工厂方法接口。
    """
    
    @abstractmethod
    def connect(self, addr: Tuple[str, int]) -> SyncTunnel:
        """
        建立同步隧道连接
        
        Args:
            addr: 目标地址 (host, port)
            
        Returns:
            SyncTunnel 实例
            
        Raises:
            ConnectionError: 连接失败
        """
        pass


class AsyncTunnelConnector(ABC):
    """
    异步隧道连接器抽象基类
    
    定义创建异步隧道连接的工厂方法接口。
    """
    
    @abstractmethod
    async def connect(self, addr: Tuple[str, int]) -> AsyncTunnel:
        """
        异步建立隧道连接
        
        Args:
            addr: 目标地址 (host, port)
            
        Returns:
            AsyncTunnel 实例
            
        Raises:
            ConnectionError: 连接失败
        """
        pass