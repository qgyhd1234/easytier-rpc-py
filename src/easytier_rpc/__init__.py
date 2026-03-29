"""
EasyTier RPC 客户端库

支持同步和异步接口，提供完整的压缩和分片功能。
"""

from easytier_rpc.api.sync import SyncEasyTierClient
from easytier_rpc.api.async_impl import AsyncEasyTierClient
from easytier_rpc.api.models import Peer, Route, NodeInfo, PeerConnection
from easytier_rpc.errors.exceptions import EasyTierError, RpcError, ConnectionError

__version__ = "0.2.0"
__all__ = [
    "SyncEasyTierClient",
    "AsyncEasyTierClient",
    "Peer",
    "Route",
    "NodeInfo",
    "PeerConnection",
    "EasyTierError",
    "RpcError",
    "ConnectionError",
]