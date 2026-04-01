"""
TcpProxyRpc 服务模块

提供 TCP 代理管理的 RPC 方法。
"""

from typing import List

from easytier_rpc.api.services._base import ServiceBase, AsyncServiceBase
from easytier_rpc.api.models.tcp_proxy import TcpProxyEntry

from easytier_rpc.proto.api_instance_pb2 import (
    ListTcpProxyEntryRequest,
    ListTcpProxyEntryResponse,
)


class TcpProxyServiceSync(ServiceBase):
    """
    TcpProxyRpc 同步服务

    提供 TCP 代理管理的方法。
    """

    SERVICE_NAME = "TcpProxyRpc"

    # 方法索引常量
    METHOD_LIST_TCP_PROXY_ENTRY = 1

    def list_tcp_proxy_entries(self) -> List[TcpProxyEntry]:
        """
        列出所有 TCP 代理条目

        Returns:
            TcpProxyEntry 列表
        """
        request = ListTcpProxyEntryRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_LIST_TCP_PROXY_ENTRY,
            request.SerializeToString()
        )

        response = ListTcpProxyEntryResponse()
        response.ParseFromString(response_data)

        return [TcpProxyEntry.from_pb(entry) for entry in response.entries]


class TcpProxyServiceAsync(AsyncServiceBase):
    """
    TcpProxyRpc 异步服务

    提供 TCP 代理管理的异步方法。
    """

    SERVICE_NAME = "TcpProxyRpc"

    # 方法索引常量
    METHOD_LIST_TCP_PROXY_ENTRY = 1

    async def list_tcp_proxy_entries(self) -> List[TcpProxyEntry]:
        """
        异步列出所有 TCP 代理条目

        Returns:
            TcpProxyEntry 列表
        """
        request = ListTcpProxyEntryRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_LIST_TCP_PROXY_ENTRY,
            request.SerializeToString()
        )

        response = ListTcpProxyEntryResponse()
        response.ParseFromString(response_data)

        return [TcpProxyEntry.from_pb(entry) for entry in response.entries]