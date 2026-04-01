"""
服务模块

提供所有 EasyTier RPC 服务的高级 API 实现。

服务分类:
- 实例级服务 (需要 instance_name):
  - PeerManageRpc: 对等体和路由管理
  - ConnectorManageRpc: 连接器管理
  - MappedListenerManageRpc: 映射监听器管理
  - VpnPortalRpc: VPN 门户信息
  - TcpProxyRpc: TCP 代理管理
  - AclManageRpc: ACL 规则管理
  - PortForwardManageRpc: 端口转发管理
  - StatsRpc: 统计信息获取
  - CredentialManageRpc: 凭证管理

- 管理级服务 (管理多实例):
  - WebClientService: 网络实例生命周期管理

- 配置级服务 (全局配置):
  - ConfigRpc: 配置管理
  - MagicDnsServerRpc: Magic DNS 管理
  - LoggerRpc: 日志配置管理
"""

# 基类
from easytier_rpc.api.services._base import (
    ServiceBase,
    AsyncServiceBase,
    ManageServiceBase,
    AsyncManageServiceBase,
)

# 实例级服务
from easytier_rpc.api.services.peer_manage import (
    PeerManageServiceSync,
    PeerManageServiceAsync,
)
from easytier_rpc.api.services.connector_manage import (
    ConnectorManageServiceSync,
    ConnectorManageServiceAsync,
)
from easytier_rpc.api.services.stats import (
    StatsServiceSync,
    StatsServiceAsync,
)
from easytier_rpc.api.services.mapped_listener import (
    MappedListenerServiceSync,
    MappedListenerServiceAsync,
)
from easytier_rpc.api.services.vpn_portal import (
    VpnPortalServiceSync,
    VpnPortalServiceAsync,
)
from easytier_rpc.api.services.tcp_proxy import (
    TcpProxyServiceSync,
    TcpProxyServiceAsync,
)
from easytier_rpc.api.services.acl_manage import (
    AclManageServiceSync,
    AclManageServiceAsync,
)
from easytier_rpc.api.services.port_forward import (
    PortForwardServiceSync,
    PortForwardServiceAsync,
)
from easytier_rpc.api.services.credential_manage import (
    CredentialManageServiceSync,
    CredentialManageServiceAsync,
)

# 管理级服务
from easytier_rpc.api.services.web_client import (
    WebClientServiceSync,
    WebClientServiceAsync,
)

# 配置级服务
from easytier_rpc.api.services.config_rpc import (
    ConfigServiceSync,
    ConfigServiceAsync,
)
from easytier_rpc.api.services.magic_dns import (
    MagicDnsServiceSync,
    MagicDnsServiceAsync,
)
from easytier_rpc.api.services.logger_rpc import (
    LoggerServiceSync,
    LoggerServiceAsync,
)

__all__ = [
    # 基类
    "ServiceBase",
    "AsyncServiceBase",
    "ManageServiceBase",
    "AsyncManageServiceBase",
    # 实例级服务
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
    # 管理级服务
    "WebClientServiceSync",
    "WebClientServiceAsync",
    # 配置级服务
    "ConfigServiceSync",
    "ConfigServiceAsync",
    "MagicDnsServiceSync",
    "MagicDnsServiceAsync",
    "LoggerServiceSync",
    "LoggerServiceAsync",
]