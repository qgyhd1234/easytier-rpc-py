"""
数据模型

定义所有 EasyTier RPC 相关的数据模型。
"""

# 通用模型（向后兼容）
from easytier_rpc.api.models.common import (
    Peer,
    PeerConnection,
    Route,
    NodeInfo,
)

# 连接器模型
from easytier_rpc.api.models.connector import (
    Connector,
    ConnectorStatus,
)

# 统计模型
from easytier_rpc.api.models.stats import (
    MetricSnapshot,
    StatsInfo,
    PrometheusStats,
)

# VPN 门户模型
from easytier_rpc.api.models.vpn_portal import VpnPortalInfo

# TCP 代理模型
from easytier_rpc.api.models.tcp_proxy import (
    TcpProxyEntry,
    TcpProxyEntryState,
    TcpProxyEntryTransportType,
)

# ACL 模型
from easytier_rpc.api.models.acl import (
    AclStats,
    Whitelist,
)

# 凭证模型
from easytier_rpc.api.models.credential import (
    CredentialInfo,
    GeneratedCredential,
)

# 网络实例模型
from easytier_rpc.api.models.network_instance import (
    NetworkMeta,
    MyNodeInfo,
    NetworkInstanceRunningInfo,
    PortForwardConfig,
    MappedListener,
)

# 配置模型
from easytier_rpc.api.models.config import (
    ConfigPatchAction,
    PortForwardPatch,
    StringPatch,
    UrlPatch,
    InstanceConfigPatch,
)

# DNS 模型
from easytier_rpc.api.models.dns import (
    DnsRecordA,
    DnsRecordSOA,
    DnsRecord,
    DnsRecordList,
    DnsRecordsMap,
)

# 日志模型
from easytier_rpc.api.models.logger import LogLevel

# 外部网络模型
from easytier_rpc.api.models.foreign_network import (
    TrustedKeyInfo,
    ForeignNetworkEntry,
    OneForeignNetwork,
    GlobalForeignNetworks,
    GlobalForeignNetworkMap,
)

__all__ = [
    # 通用模型（向后兼容）
    "Peer",
    "PeerConnection",
    "Route",
    "NodeInfo",
    # 连接器
    "Connector",
    "ConnectorStatus",
    # 统计
    "MetricSnapshot",
    "StatsInfo",
    "PrometheusStats",
    # VPN 门户
    "VpnPortalInfo",
    # TCP 代理
    "TcpProxyEntry",
    "TcpProxyEntryState",
    "TcpProxyEntryTransportType",
    # ACL
    "AclStats",
    "Whitelist",
    # 凭证
    "CredentialInfo",
    "GeneratedCredential",
    # 网络实例
    "NetworkMeta",
    "MyNodeInfo",
    "NetworkInstanceRunningInfo",
    "PortForwardConfig",
    "MappedListener",
    # 配置
    "ConfigPatchAction",
    "PortForwardPatch",
    "StringPatch",
    "UrlPatch",
    "InstanceConfigPatch",
    # DNS
    "DnsRecordA",
    "DnsRecordSOA",
    "DnsRecord",
    "DnsRecordList",
    "DnsRecordsMap",
    # 日志
    "LogLevel",
    # 外部网络
    "TrustedKeyInfo",
    "ForeignNetworkEntry",
    "OneForeignNetwork",
    "GlobalForeignNetworks",
    "GlobalForeignNetworkMap",
]