"""
Mock Tunnel 实现

用于测试的模拟隧道实现。
"""

import asyncio
from typing import Optional, List
from queue import Queue
from threading import Lock

from easytier_rpc.transport.base import SyncTunnel, AsyncTunnel


class MockSyncTunnel(SyncTunnel):
    """
    同步 Mock Tunnel
    
    用于测试同步 RPC 客户端。
    """
    
    def __init__(self):
        self._connected = True
        self._send_queue: List[bytes] = []
        self._recv_queue: Queue = Queue()
        self._lock = Lock()
    
    def send(self, data: bytes) -> None:
        if not self._connected:
            raise ConnectionError("连接已关闭")
        with self._lock:
            self._send_queue.append(data)
    
    def recv(self, timeout: Optional[float] = None) -> bytes:
        if not self._connected:
            raise ConnectionError("连接已关闭")
        try:
            return self._recv_queue.get(timeout=timeout)
        except Exception:
            raise TimeoutError("接收超时")
    
    def close(self) -> None:
        self._connected = False
    
    @property
    def connected(self) -> bool:
        return self._connected
    
    def push_response(self, data: bytes) -> None:
        """推送响应数据到接收队列"""
        self._recv_queue.put(data)
    
    def get_sent_data(self) -> List[bytes]:
        """获取所有已发送的数据"""
        with self._lock:
            return list(self._send_queue)
    
    def clear(self) -> None:
        """清空队列"""
        with self._lock:
            self._send_queue.clear()
        while not self._recv_queue.empty():
            try:
                self._recv_queue.get_nowait()
            except:
                break


class MockAsyncTunnel(AsyncTunnel):
    """
    异步 Mock Tunnel
    
    用于测试异步 RPC 客户端。
    """
    
    def __init__(self):
        self._connected = True
        self._send_queue: asyncio.Queue = asyncio.Queue()
        self._recv_queue: asyncio.Queue = asyncio.Queue()
    
    async def send(self, data: bytes) -> None:
        if not self._connected:
            raise ConnectionError("连接已关闭")
        await self._send_queue.put(data)
    
    async def recv(self, timeout: Optional[float] = None) -> bytes:
        if not self._connected:
            raise ConnectionError("连接已关闭")
        try:
            if timeout:
                return await asyncio.wait_for(self._recv_queue.get(), timeout)
            else:
                return await self._recv_queue.get()
        except asyncio.TimeoutError:
            raise TimeoutError("接收超时")
    
    async def close(self) -> None:
        self._connected = False
    
    @property
    def connected(self) -> bool:
        return self._connected
    
    async def push_response(self, data: bytes) -> None:
        """推送响应数据到接收队列"""
        await self._recv_queue.put(data)
    
    async def get_sent_data(self) -> List[bytes]:
        """获取所有已发送的数据"""
        result = []
        while not self._send_queue.empty():
            try:
                result.append(self._send_queue.get_nowait())
            except asyncio.QueueEmpty:
                break
        return result