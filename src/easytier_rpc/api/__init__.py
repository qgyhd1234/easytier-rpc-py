"""
高级 API 模块

提供用户友好的 EasyTier 客户端接口。

Usage:
    # 同步客户端
    from easytier_rpc import SyncEasyTierClient

    with SyncEasyTierClient('my-network', '127.0.0.1', 15999) as client:
        peers = client.peer.list_peers()
        routes = client.peer.list_routes()
        stats = client.stats.get_stats()

    # 异步客户端
    from easytier_rpc import AsyncEasyTierClient

    async with AsyncEasyTierClient('my-network', '127.0.0.1', 15999) as client:
        peers = await client.peer.list_peers()
        routes = await client.peer.list_routes()
"""

# 客户端
from easytier_rpc.api.sync import SyncEasyTierClient
from easytier_rpc.api.async_impl import AsyncEasyTierClient

# 数据模型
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
    TcpProxyEntryState,
    TcpProxyEntryTransportType,
    AclStats,
    Whitelist,
    CredentialInfo,
    GeneratedCredential,
    NetworkMeta,
    MyNodeInfo,
    NetworkInstanceRunningInfo,
    PortForwardConfig,
    MappedListener,
    ConfigPatchAction,
    PortForwardPatch,
    StringPatch,
    UrlPatch,
    InstanceConfigPatch,
    DnsRecordA,
    DnsRecordSOA,
    DnsRecord,
    DnsRecordList,
    DnsRecordsMap,
    LogLevel,
    TrustedKeyInfo,
    ForeignNetworkEntry,
    OneForeignNetwork,
    GlobalForeignNetworks,
    GlobalForeignNetworkMap,
)

# 服务模块
from easytier_rpc.api.services import (
    ServiceBase,
    AsyncServiceBase,
    ManageServiceBase,
    AsyncManageServiceBase,
    PeerManageServiceSync,
    PeerManageServiceAsync,
    ConnectorManageServiceSync,
    ConnectorManageServiceAsync,
    StatsServiceSync,
    StatsServiceAsync,
    MappedListenerServiceSync,
    MappedListenerServiceAsync,
    VpnPortalServiceSync,
    VpnPortalServiceAsync,
    TcpProxyServiceSync,
    TcpProxyServiceAsync,
    AclManageServiceSync,
    AclManageServiceAsync,
    PortForwardServiceSync,
    PortForwardServiceAsync,
    CredentialManageServiceSync,
    CredentialManageServiceAsync,
    WebClientServiceSync,
    WebClientServiceAsync,
    ConfigServiceSync,
    ConfigServiceAsync,
    MagicDnsServiceSync,
    MagicDnsServiceAsync,
    LoggerServiceSync,
    LoggerServiceAsync,
)

__all__ = [
    # 客户端
    "SyncEasyTierClient",
    "AsyncEasyTierClient",
    # 数据模型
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
    "TcpProxyEntryState",
    "TcpProxyEntryTransportType",
    "AclStats",
    "Whitelist",
    "CredentialInfo",
    "GeneratedCredential",
    "NetworkMeta",
    "MyNodeInfo",
    "NetworkInstanceRunningInfo",
    "PortForwardConfig",
    "MappedListener",
    "ConfigPatchAction",
    "PortForwardPatch",
    "StringPatch",
    "UrlPatch",
    "InstanceConfigPatch",
    "DnsRecordA",
    "DnsRecordSOA",
    "DnsRecord",
    "DnsRecordList",
    "DnsRecordsMap",
    "LogLevel",
    "TrustedKeyInfo",
    "ForeignNetworkEntry",
    "OneForeignNetwork",
    "GlobalForeignNetworks",
    "GlobalForeignNetworkMap",
    # 服务基类
    "ServiceBase",
    "AsyncServiceBase",
    "ManageServiceBase",
    "AsyncManageServiceBase",
    # 服务
    "PeerManageServiceSync",
    "PeerManageServiceAsync",
    "ConnectorManageServiceSync",
    "ConnectorManageServiceAsync",
    "StatsServiceSync",
    "StatsServiceAsync",
    "MappedListenerServiceSync",
    "MappedListenerServiceAsync",
    "VpnPortalServiceSync",
    "VpnPortalServiceAsync",
    "TcpProxyServiceSync",
    "TcpProxyServiceAsync",
    "AclManageServiceSync",
    "AclManageServiceAsync",
    "PortForwardServiceSync",
    "PortForwardServiceAsync",
    "CredentialManageServiceSync",
    "CredentialManageServiceAsync",
    "WebClientServiceSync",
    "WebClientServiceAsync",
    "ConfigServiceSync",
    "ConfigServiceAsync",
    "MagicDnsServiceSync",
    "MagicDnsServiceAsync",
    "LoggerServiceSync",
    "LoggerServiceAsync",
]