"""
传输层模块

提供同步和异步隧道的抽象接口及实现。
"""

from easytier_rpc.transport.base import (
    SyncTunnel, AsyncTunnel, 
    SyncTunnelConnector, AsyncTunnelConnector
)
from easytier_rpc.transport.sync_impl import SyncTcpTunnel, SyncTcpConnector
from easytier_rpc.transport.async_impl import AsyncTcpTunnel, AsyncTcpConnector

__all__ = [
    # 抽象基类
    "SyncTunnel",
    "AsyncTunnel",
    "SyncTunnelConnector",
    "AsyncTunnelConnector",
    # TCP 实现
    "SyncTcpTunnel",
    "SyncTcpConnector",
    "AsyncTcpTunnel",
    "AsyncTcpConnector",
]