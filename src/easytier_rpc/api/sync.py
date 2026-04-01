"""
同步高级 API

提供同步的 EasyTier 客户端实现。
"""

import logging
from typing import Optional

from easytier_rpc.client.sync import SyncRpcClient

# 导入所有服务
from easytier_rpc.api.services.peer_manage import PeerManageServiceSync
from easytier_rpc.api.services.connector_manage import ConnectorManageServiceSync
from easytier_rpc.api.services.stats import StatsServiceSync
from easytier_rpc.api.services.mapped_listener import MappedListenerServiceSync
from easytier_rpc.api.services.vpn_portal import VpnPortalServiceSync
from easytier_rpc.api.services.tcp_proxy import TcpProxyServiceSync
from easytier_rpc.api.services.acl_manage import AclManageServiceSync
from easytier_rpc.api.services.port_forward import PortForwardServiceSync
from easytier_rpc.api.services.credential_manage import CredentialManageServiceSync
from easytier_rpc.api.services.web_client import WebClientServiceSync
from easytier_rpc.api.services.config_rpc import ConfigServiceSync
from easytier_rpc.api.services.magic_dns import MagicDnsServiceSync
from easytier_rpc.api.services.logger_rpc import LoggerServiceSync

logger = logging.getLogger(__name__)


class SyncEasyTierClient:
    """
    同步 EasyTier 客户端

    聚合所有服务模块，提供统一的访问入口。

    Usage:
        with SyncEasyTierClient('my-network', '127.0.0.1', 15999) as client:
            peers = client.peer.list_peers()
            routes = client.peer.list_routes()
            stats = client.stats.get_stats()
    """

    def __init__(
        self,
        instance_name: str,
        host: str = "127.0.0.1",
        port: int = 15999,
        timeout_ms: int = 5000,
        compression_enabled: bool = False
    ):
        """
        初始化同步客户端

        Args:
            instance_name: EasyTier 实例名称
            host: RPC 服务地址
            port: RPC 服务端口
            timeout_ms: 默认超时时间（毫秒）
            compression_enabled: 是否启用压缩
        """
        self._instance_name = instance_name
        self._host = host
        self._port = port
        self._timeout_ms = timeout_ms
        self._compression_enabled = compression_enabled

        # RPC 客户端
        self._rpc_client = SyncRpcClient(
            timeout_ms=timeout_ms,
            compression_enabled=compression_enabled
        )

        # 服务模块（延迟初始化）
        self._peer: Optional[PeerManageServiceSync] = None
        self._connector: Optional[ConnectorManageServiceSync] = None
        self._stats: Optional[StatsServiceSync] = None
        self._mapped_listener: Optional[MappedListenerServiceSync] = None
        self._vpn_portal: Optional[VpnPortalServiceSync] = None
        self._tcp_proxy: Optional[TcpProxyServiceSync] = None
        self._acl: Optional[AclManageServiceSync] = None
        self._port_forward: Optional[PortForwardServiceSync] = None
        self._credential: Optional[CredentialManageServiceSync] = None
        self._web_client: Optional[WebClientServiceSync] = None
        self._config: Optional[ConfigServiceSync] = None
        self._dns: Optional[MagicDnsServiceSync] = None
        self._logger_service: Optional[LoggerServiceSync] = None

    def connect(self) -> None:
        """建立连接"""
        self._rpc_client.connect((self._host, self._port))
        self._init_services()

    def close(self) -> None:
        """关闭连接"""
        self._rpc_client.close()

    def _init_services(self) -> None:
        """初始化所有服务模块"""
        # 实例级服务
        self._peer = PeerManageServiceSync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._connector = ConnectorManageServiceSync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._stats = StatsServiceSync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._mapped_listener = MappedListenerServiceSync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._vpn_portal = VpnPortalServiceSync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._tcp_proxy = TcpProxyServiceSync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._acl = AclManageServiceSync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._port_forward = PortForwardServiceSync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._credential = CredentialManageServiceSync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )

        # 管理级服务
        self._web_client = WebClientServiceSync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )

        # 配置级服务
        self._config = ConfigServiceSync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._dns = MagicDnsServiceSync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._logger_service = LoggerServiceSync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )

    # ========== 服务属性 ==========

    @property
    def peer(self) -> PeerManageServiceSync:
        """PeerManageRpc 服务"""
        if self._peer is None:
            raise RuntimeError("Client not connected. Call connect() first.")
        return self._peer

    @property
    def connector(self) -> ConnectorManageServiceSync:
        """ConnectorManageRpc 服务"""
        if self._connector is None:
            raise RuntimeError("Client not connected. Call connect() first.")
        return self._connector

    @property
    def stats(self) -> StatsServiceSync:
        """StatsRpc 服务"""
        if self._stats is None:
            raise RuntimeError("Client not connected. Call connect() first.")
        return self._stats

    @property
    def mapped_listener(self) -> MappedListenerServiceSync:
        """MappedListenerManageRpc 服务"""
        if self._mapped_listener is None:
            raise RuntimeError("Client not connected. Call connect() first.")
        return self._mapped_listener

    @property
    def vpn_portal(self) -> VpnPortalServiceSync:
        """VpnPortalRpc 服务"""
        if self._vpn_portal is None:
            raise RuntimeError("Client not connected. Call connect() first.")
        return self._vpn_portal

    @property
    def tcp_proxy(self) -> TcpProxyServiceSync:
        """TcpProxyRpc 服务"""
        if self._tcp_proxy is None:
            raise RuntimeError("Client not connected. Call connect() first.")
        return self._tcp_proxy

    @property
    def acl(self) -> AclManageServiceSync:
        """AclManageRpc 服务"""
        if self._acl is None:
            raise RuntimeError("Client not connected. Call connect() first.")
        return self._acl

    @property
    def port_forward(self) -> PortForwardServiceSync:
        """PortForwardManageRpc 服务"""
        if self._port_forward is None:
            raise RuntimeError("Client not connected. Call connect() first.")
        return self._port_forward

    @property
    def credential(self) -> CredentialManageServiceSync:
        """CredentialManageRpc 服务"""
        if self._credential is None:
            raise RuntimeError("Client not connected. Call connect() first.")
        return self._credential

    @property
    def web(self) -> WebClientServiceSync:
        """WebClientService 服务"""
        if self._web_client is None:
            raise RuntimeError("Client not connected. Call connect() first.")
        return self._web_client

    @property
    def config(self) -> ConfigServiceSync:
        """ConfigRpc 服务"""
        if self._config is None:
            raise RuntimeError("Client not connected. Call connect() first.")
        return self._config

    @property
    def dns(self) -> MagicDnsServiceSync:
        """MagicDnsServerRpc 服务"""
        if self._dns is None:
            raise RuntimeError("Client not connected. Call connect() first.")
        return self._dns

    @property
    def logger_service(self) -> LoggerServiceSync:
        """LoggerRpc 服务"""
        if self._logger_service is None:
            raise RuntimeError("Client not connected. Call connect() first.")
        return self._logger_service

    # ========== 上下文管理器 ==========

    def __enter__(self) -> 'SyncEasyTierClient':
        """进入上下文，自动连接"""
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> bool:
        """退出上下文，自动关闭"""
        self.close()
        return False