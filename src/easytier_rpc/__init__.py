"""
EasyTier RPC 客户端库

支持同步和异步接口，提供完整的压缩和分片功能。

Usage:
    # 同步客户端
    from easytier_rpc import SyncEasyTierClient

    with SyncEasyTierClient('my-network', '127.0.0.1', 15999) as client:
        peers = client.peer.list_peers()
        routes = client.peer.list_routes()
        node = client.peer.get_node_info()
        stats = client.stats.get_stats()

    # 异步客户端
    from easytier_rpc import AsyncEasyTierClient

    async with AsyncEasyTierClient('my-network', '127.0.0.1', 15999) as client:
        peers = await client.peer.list_peers()
"""

# 客户端
from easytier_rpc.api.sync import SyncEasyTierClient
from easytier_rpc.api.async_impl import AsyncEasyTierClient

# 核心数据模型
from easytier_rpc.api.models import (
    Peer,
    PeerConnection,
    Route,
    NodeInfo,
    Connector,
    ConnectorStatus,
    MetricSnapshot,
    StatsInfo,
    PrometheusStats,
    VpnPortalInfo,
    TcpProxyEntry,
    AclStats,
    Whitelist,
    CredentialInfo,
    GeneratedCredential,
    NetworkMeta,
    NetworkInstanceRunningInfo,
    PortForwardConfig,
    MappedListener,
    LogLevel,
    ForeignNetworkEntry,
    GlobalForeignNetworkMap,
)

# 异常
from easytier_rpc.errors.exceptions import (
    EasyTierError,
    RpcError,
    ConnectionError,
)

__version__ = "0.2.0"

__all__ = [
    # 客户端
    "SyncEasyTierClient",
    "AsyncEasyTierClient",
    # 核心数据模型
    "Peer",
    "PeerConnection",
    "Route",
    "NodeInfo",
    "Connector",
    "ConnectorStatus",
    "MetricSnapshot",
    "StatsInfo",
    "PrometheusStats",
    "VpnPortalInfo",
    "TcpProxyEntry",
    "AclStats",
    "Whitelist",
    "CredentialInfo",
    "GeneratedCredential",
    "NetworkMeta",
    "NetworkInstanceRunningInfo",
    "PortForwardConfig",
    "MappedListener",
    "LogLevel",
    "ForeignNetworkEntry",
    "GlobalForeignNetworkMap",
    # 异常
    "EasyTierError",
    "RpcError",
    "ConnectionError",
]