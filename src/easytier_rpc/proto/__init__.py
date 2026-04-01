"""
Protobuf 消息定义模块

包含 EasyTier RPC 所需的所有 Protobuf 消息类型。

生成命令:
cd EasyTier/easytier/src/proto
protoc --python_out=. *.proto
然后将生成的 *_pb2.py 文件复制到此目录
"""

from easytier_rpc.proto.common_pb2 import (
    RpcPacket,
    RpcRequest,
    RpcResponse,
    RpcDescriptor,
    RpcCompressionInfo,
    CompressionAlgoPb,
    UUID,
    Ipv4Addr,
    Ipv6Addr,
    IpAddr,
    Void,
)

from easytier_rpc.proto.error_pb2 import Error

# ========== api_instance.proto ==========
from easytier_rpc.proto.api_instance_pb2 import (
    # 实例标识
    InstanceIdentifier,
    # PeerManageRpc
    ListPeerRequest,
    ListPeerResponse,
    ListRouteRequest,
    ListRouteResponse,
    ShowNodeInfoRequest,
    ShowNodeInfoResponse,
    DumpRouteRequest,
    DumpRouteResponse,
    ListForeignNetworkRequest,
    ListForeignNetworkResponse,
    ListGlobalForeignNetworkRequest,
    ListGlobalForeignNetworkResponse,
    # ConnectorManageRpc
    ListConnectorRequest,
    ListConnectorResponse,
    Connector,
    ConnectorStatus,
    # MappedListenerManageRpc
    ListMappedListenerRequest,
    ListMappedListenerResponse,
    MappedListener,
    # VpnPortalRpc
    GetVpnPortalInfoRequest,
    GetVpnPortalInfoResponse,
    VpnPortalInfo,
    # TcpProxyRpc
    ListTcpProxyEntryRequest,
    ListTcpProxyEntryResponse,
    TcpProxyEntry,
    TcpProxyEntryState,
    TcpProxyEntryTransportType,
    # AclManageRpc
    GetAclStatsRequest,
    GetAclStatsResponse,
    GetWhitelistRequest,
    GetWhitelistResponse,
    # PortForwardManageRpc
    ListPortForwardRequest,
    ListPortForwardResponse,
    # StatsRpc
    GetStatsRequest,
    GetStatsResponse,
    GetPrometheusStatsRequest,
    GetPrometheusStatsResponse,
    MetricSnapshot,
    # CredentialManageRpc
    GenerateCredentialRequest,
    GenerateCredentialResponse,
    RevokeCredentialRequest,
    RevokeCredentialResponse,
    ListCredentialsRequest,
    ListCredentialsResponse,
    CredentialInfo,
    # 数据类型
    PeerInfo,
    PeerConnInfo,
    PeerConnStats,
    Route,
    NodeInfo,
    Status,
    TrustedKeyInfoPb,
    ForeignNetworkEntryPb,
)

# ========== api_manage.proto ==========
from easytier_rpc.proto.api_manage_pb2 import (
    # WebClientService
    ValidateConfigRequest,
    ValidateConfigResponse,
    RunNetworkInstanceRequest,
    RunNetworkInstanceResponse,
    RetainNetworkInstanceRequest,
    RetainNetworkInstanceResponse,
    CollectNetworkInfoRequest,
    CollectNetworkInfoResponse,
    ListNetworkInstanceRequest,
    ListNetworkInstanceResponse,
    DeleteNetworkInstanceRequest,
    DeleteNetworkInstanceResponse,
    GetNetworkInstanceConfigRequest,
    GetNetworkInstanceConfigResponse,
    ListNetworkInstanceMetaRequest,
    ListNetworkInstanceMetaResponse,
    # 数据类型
    NetworkConfig,
    PortForwardConfig,
    MyNodeInfo,
    NetworkInstanceRunningInfo,
    NetworkInstanceRunningInfoMap,
    NetworkMeta,
    NetworkingMethod,
)

# ========== api_config.proto ==========
from easytier_rpc.proto.api_config_pb2 import (
    # ConfigRpc
    PatchConfigRequest,
    PatchConfigResponse,
    GetConfigRequest,
    GetConfigResponse,
    # 数据类型
    InstanceConfigPatch,
    PortForwardPatch,
    StringPatch,
    UrlPatch,
    AclPatch,
    ProxyNetworkPatch,
    RoutePatch,
    ExitNodePatch,
    ConfigPatchAction,
)

# ========== api_logger.proto ==========
from easytier_rpc.proto.api_logger_pb2 import (
    # LoggerRpc
    SetLoggerConfigRequest,
    SetLoggerConfigResponse,
    GetLoggerConfigRequest,
    GetLoggerConfigResponse,
    LogLevel,
)

# ========== magic_dns.proto ==========
from easytier_rpc.proto.magic_dns_pb2 import (
    # MagicDnsServerRpc
    HandshakeRequest,
    HandshakeResponse,
    UpdateDnsRecordRequest,
    GetDnsRecordResponse,
    # 数据类型
    DnsRecordA,
    DnsRecordSOA,
    DnsRecord,
    DnsRecordList,
)

# InstanceSelector is a nested class inside InstanceIdentifier
InstanceSelector = InstanceIdentifier.InstanceSelector

__all__ = [
    # Common
    "RpcPacket",
    "RpcRequest",
    "RpcResponse",
    "RpcDescriptor",
    "RpcCompressionInfo",
    "CompressionAlgoPb",
    "UUID",
    "Ipv4Addr",
    "Ipv6Addr",
    "IpAddr",
    "Void",
    # Error
    "Error",
    # Instance
    "InstanceIdentifier",
    "InstanceSelector",
    # PeerManageRpc
    "ListPeerRequest",
    "ListPeerResponse",
    "ListRouteRequest",
    "ListRouteResponse",
    "ShowNodeInfoRequest",
    "ShowNodeInfoResponse",
    "DumpRouteRequest",
    "DumpRouteResponse",
    "ListForeignNetworkRequest",
    "ListForeignNetworkResponse",
    "ListGlobalForeignNetworkRequest",
    "ListGlobalForeignNetworkResponse",
    # ConnectorManageRpc
    "ListConnectorRequest",
    "ListConnectorResponse",
    "Connector",
    "ConnectorStatus",
    # MappedListenerManageRpc
    "ListMappedListenerRequest",
    "ListMappedListenerResponse",
    "MappedListener",
    # VpnPortalRpc
    "GetVpnPortalInfoRequest",
    "GetVpnPortalInfoResponse",
    "VpnPortalInfo",
    # TcpProxyRpc
    "ListTcpProxyEntryRequest",
    "ListTcpProxyEntryResponse",
    "TcpProxyEntry",
    "TcpProxyEntryState",
    "TcpProxyEntryTransportType",
    # AclManageRpc
    "GetAclStatsRequest",
    "GetAclStatsResponse",
    "GetWhitelistRequest",
    "GetWhitelistResponse",
    # PortForwardManageRpc
    "ListPortForwardRequest",
    "ListPortForwardResponse",
    # StatsRpc
    "GetStatsRequest",
    "GetStatsResponse",
    "GetPrometheusStatsRequest",
    "GetPrometheusStatsResponse",
    "MetricSnapshot",
    # CredentialManageRpc
    "GenerateCredentialRequest",
    "GenerateCredentialResponse",
    "RevokeCredentialRequest",
    "RevokeCredentialResponse",
    "ListCredentialsRequest",
    "ListCredentialsResponse",
    "CredentialInfo",
    # Data types
    "PeerInfo",
    "PeerConnInfo",
    "PeerConnStats",
    "Route",
    "NodeInfo",
    "Status",
    "TrustedKeyInfoPb",
    "ForeignNetworkEntryPb",
    # WebClientService
    "ValidateConfigRequest",
    "ValidateConfigResponse",
    "RunNetworkInstanceRequest",
    "RunNetworkInstanceResponse",
    "RetainNetworkInstanceRequest",
    "RetainNetworkInstanceResponse",
    "CollectNetworkInfoRequest",
    "CollectNetworkInfoResponse",
    "ListNetworkInstanceRequest",
    "ListNetworkInstanceResponse",
    "DeleteNetworkInstanceRequest",
    "DeleteNetworkInstanceResponse",
    "GetNetworkInstanceConfigRequest",
    "GetNetworkInstanceConfigResponse",
    "ListNetworkInstanceMetaRequest",
    "ListNetworkInstanceMetaResponse",
    "NetworkConfig",
    "PortForwardConfig",
    "MyNodeInfo",
    "NetworkInstanceRunningInfo",
    "NetworkInstanceRunningInfoMap",
    "NetworkMeta",
    "NetworkingMethod",
    # ConfigRpc
    "PatchConfigRequest",
    "PatchConfigResponse",
    "GetConfigRequest",
    "GetConfigResponse",
    "InstanceConfigPatch",
    "PortForwardPatch",
    "StringPatch",
    "UrlPatch",
    "AclPatch",
    "ProxyNetworkPatch",
    "RoutePatch",
    "ExitNodePatch",
    "ConfigPatchAction",
    # LoggerRpc
    "SetLoggerConfigRequest",
    "SetLoggerConfigResponse",
    "GetLoggerConfigRequest",
    "GetLoggerConfigResponse",
    "LogLevel",
    # MagicDnsServerRpc
    "HandshakeRequest",
    "HandshakeResponse",
    "UpdateDnsRecordRequest",
    "GetDnsRecordResponse",
    "DnsRecordA",
    "DnsRecordSOA",
    "DnsRecord",
    "DnsRecordList",
]