"""
异步高级 API

提供异步的 EasyTier 客户端实现。
"""

import logging
from typing import Optional

from easytier_rpc.client.async_impl import AsyncRpcClient

# 导入所有异步服务
from easytier_rpc.api.services.peer_manage import PeerManageServiceAsync
from easytier_rpc.api.services.connector_manage import ConnectorManageServiceAsync
from easytier_rpc.api.services.stats import StatsServiceAsync
from easytier_rpc.api.services.mapped_listener import MappedListenerServiceAsync
from easytier_rpc.api.services.vpn_portal import VpnPortalServiceAsync
from easytier_rpc.api.services.tcp_proxy import TcpProxyServiceAsync
from easytier_rpc.api.services.acl_manage import AclManageServiceAsync
from easytier_rpc.api.services.port_forward import PortForwardServiceAsync
from easytier_rpc.api.services.credential_manage import CredentialManageServiceAsync
from easytier_rpc.api.services.web_client import WebClientServiceAsync
from easytier_rpc.api.services.config_rpc import ConfigServiceAsync
from easytier_rpc.api.services.magic_dns import MagicDnsServiceAsync
from easytier_rpc.api.services.logger_rpc import LoggerServiceAsync

logger = logging.getLogger(__name__)


class AsyncEasyTierClient:
    """
    异步 EasyTier 客户端

    聚合所有服务模块，提供统一的访问入口。

    Usage:
        async with AsyncEasyTierClient('my-network', '127.0.0.1', 15999) as client:
            peers = await client.peer.list_peers()
            routes = await client.peer.list_routes()
            stats = await client.stats.get_stats()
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
        初始化异步客户端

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
        self._rpc_client = AsyncRpcClient(
            timeout_ms=timeout_ms,
            compression_enabled=compression_enabled
        )

        # 服务模块（延迟初始化）
        self._peer: Optional[PeerManageServiceAsync] = None
        self._connector: Optional[ConnectorManageServiceAsync] = None
        self._stats: Optional[StatsServiceAsync] = None
        self._mapped_listener: Optional[MappedListenerServiceAsync] = None
        self._vpn_portal: Optional[VpnPortalServiceAsync] = None
        self._tcp_proxy: Optional[TcpProxyServiceAsync] = None
        self._acl: Optional[AclManageServiceAsync] = None
        self._port_forward: Optional[PortForwardServiceAsync] = None
        self._credential: Optional[CredentialManageServiceAsync] = None
        self._web_client: Optional[WebClientServiceAsync] = None
        self._config: Optional[ConfigServiceAsync] = None
        self._dns: Optional[MagicDnsServiceAsync] = None
        self._logger_service: Optional[LoggerServiceAsync] = None

    async def connect(self) -> None:
        """异步建立连接"""
        await self._rpc_client.connect((self._host, self._port))
        self._init_services()

    async def close(self) -> None:
        """异步关闭连接"""
        await self._rpc_client.close()

    def _init_services(self) -> None:
        """初始化所有服务模块"""
        # 实例级服务
        self._peer = PeerManageServiceAsync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._connector = ConnectorManageServiceAsync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._stats = StatsServiceAsync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._mapped_listener = MappedListenerServiceAsync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._vpn_portal = VpnPortalServiceAsync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._tcp_proxy = TcpProxyServiceAsync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._acl = AclManageServiceAsync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._port_forward = PortForwardServiceAsync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._credential = CredentialManageServiceAsync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )

        # 管理级服务
        self._web_client = WebClientServiceAsync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )

        # 配置级服务
        self._config = ConfigServiceAsync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._dns = MagicDnsServiceAsync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )
        self._logger_service = LoggerServiceAsync(
            self._instance_name,
            self._rpc_client,
            timeout_ms=self._timeout_ms
        )

    # ========== 服务属性 ==========

    @property
    def peer(self) -> PeerManageServiceAsync:
        """PeerManageRpc 服务"""
        if self._peer is None:
            raise RuntimeError("Client not connected. Call await connect() first.")
        return self._peer

    @property
    def connector(self) -> ConnectorManageServiceAsync:
        """ConnectorManageRpc 服务"""
        if self._connector is None:
            raise RuntimeError("Client not connected. Call await connect() first.")
        return self._connector

    @property
    def stats(self) -> StatsServiceAsync:
        """StatsRpc 服务"""
        if self._stats is None:
            raise RuntimeError("Client not connected. Call await connect() first.")
        return self._stats

    @property
    def mapped_listener(self) -> MappedListenerServiceAsync:
        """MappedListenerManageRpc 服务"""
        if self._mapped_listener is None:
            raise RuntimeError("Client not connected. Call await connect() first.")
        return self._mapped_listener

    @property
    def vpn_portal(self) -> VpnPortalServiceAsync:
        """VpnPortalRpc 服务"""
        if self._vpn_portal is None:
            raise RuntimeError("Client not connected. Call await connect() first.")
        return self._vpn_portal

    @property
    def tcp_proxy(self) -> TcpProxyServiceAsync:
        """TcpProxyRpc 服务"""
        if self._tcp_proxy is None:
            raise RuntimeError("Client not connected. Call await connect() first.")
        return self._tcp_proxy

    @property
    def acl(self) -> AclManageServiceAsync:
        """AclManageRpc 服务"""
        if self._acl is None:
            raise RuntimeError("Client not connected. Call await connect() first.")
        return self._acl

    @property
    def port_forward(self) -> PortForwardServiceAsync:
        """PortForwardManageRpc 服务"""
        if self._port_forward is None:
            raise RuntimeError("Client not connected. Call await connect() first.")
        return self._port_forward

    @property
    def credential(self) -> CredentialManageServiceAsync:
        """CredentialManageRpc 服务"""
        if self._credential is None:
            raise RuntimeError("Client not connected. Call await connect() first.")
        return self._credential

    @property
    def web(self) -> WebClientServiceAsync:
        """WebClientService 服务"""
        if self._web_client is None:
            raise RuntimeError("Client not connected. Call await connect() first.")
        return self._web_client

    @property
    def config(self) -> ConfigServiceAsync:
        """ConfigRpc 服务"""
        if self._config is None:
            raise RuntimeError("Client not connected. Call await connect() first.")
        return self._config

    @property
    def dns(self) -> MagicDnsServiceAsync:
        """MagicDnsServerRpc 服务"""
        if self._dns is None:
            raise RuntimeError("Client not connected. Call await connect() first.")
        return self._dns

    @property
    def logger_service(self) -> LoggerServiceAsync:
        """LoggerRpc 服务"""
        if self._logger_service is None:
            raise RuntimeError("Client not connected. Call await connect() first.")
        return self._logger_service

    # ========== 异步上下文管理器 ==========

    async def __aenter__(self) -> 'AsyncEasyTierClient':
        """进入异步上下文，自动连接"""
        await self.connect()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> bool:
        """退出异步上下文，自动关闭"""
        await self.close()
        return False