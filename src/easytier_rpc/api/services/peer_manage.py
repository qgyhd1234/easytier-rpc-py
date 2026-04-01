"""
PeerManageRpc 服务模块

提供对等体和路由管理的所有 RPC 方法。
"""

from typing import List, Dict, TYPE_CHECKING

from easytier_rpc.api.services._base import ServiceBase, AsyncServiceBase
from easytier_rpc.api.models.common import Peer, Route, NodeInfo
from easytier_rpc.api.models.foreign_network import (
    ForeignNetworkEntry,
    GlobalForeignNetworkMap,
)

if TYPE_CHECKING:
    from easytier_rpc.proto import (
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
        GetForeignNetworkSummaryRequest,
        GetForeignNetworkSummaryResponse,
    )

# 直接导入 proto 模块
from easytier_rpc.proto.api_instance_pb2 import (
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
)


class PeerManageServiceSync(ServiceBase):
    """
    PeerManageRpc 同步服务

    提供对等体和路由管理的所有方法。
    """

    SERVICE_NAME = "PeerManageRpc"

    # 方法索引常量
    METHOD_LIST_PEER = 1
    METHOD_LIST_ROUTE = 2
    METHOD_DUMP_ROUTE = 3
    METHOD_LIST_FOREIGN_NETWORK = 4
    METHOD_LIST_GLOBAL_FOREIGN_NETWORK = 5
    METHOD_SHOW_NODE_INFO = 6
    METHOD_GET_FOREIGN_NETWORK_SUMMARY = 7

    def list_peers(self) -> List[Peer]:
        """
        列出所有对等体

        Returns:
            Peer 列表
        """
        request = ListPeerRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_LIST_PEER,
            request.SerializeToString()
        )

        response = ListPeerResponse()
        response.ParseFromString(response_data)

        return [Peer.from_pb(peer_info) for peer_info in response.peer_infos]

    def list_routes(self) -> List[Route]:
        """
        列出路由表

        Returns:
            Route 列表
        """
        request = ListRouteRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_LIST_ROUTE,
            request.SerializeToString()
        )

        response = ListRouteResponse()
        response.ParseFromString(response_data)

        return [Route.from_pb(route) for route in response.routes]

    def get_node_info(self) -> NodeInfo:
        """
        获取当前节点信息

        Returns:
            NodeInfo 实例
        """
        request = ShowNodeInfoRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_SHOW_NODE_INFO,
            request.SerializeToString()
        )

        response = ShowNodeInfoResponse()
        response.ParseFromString(response_data)

        return NodeInfo.from_pb(response.node_info)

    def dump_route(self) -> str:
        """
        导出路由详情

        Returns:
            路由详情字符串
        """
        request = DumpRouteRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_DUMP_ROUTE,
            request.SerializeToString()
        )

        response = DumpRouteResponse()
        response.ParseFromString(response_data)

        return response.result

    def list_foreign_network(
        self,
        include_trusted_keys: bool = False
    ) -> Dict[str, ForeignNetworkEntry]:
        """
        列出外部网络

        Args:
            include_trusted_keys: 是否包含可信密钥信息

        Returns:
            外部网络名称到 ForeignNetworkEntry 的映射
        """
        request = ListForeignNetworkRequest()
        self._build_request(request)
        request.include_trusted_keys = include_trusted_keys

        response_data = self._call_rpc(
            self.METHOD_LIST_FOREIGN_NETWORK,
            request.SerializeToString()
        )

        response = ListForeignNetworkResponse()
        response.ParseFromString(response_data)

        result = {}
        for network_name, entry in response.foreign_networks.items():
            result[network_name] = ForeignNetworkEntry.from_pb(entry, network_name)

        return result

    def list_global_foreign_network(self) -> GlobalForeignNetworkMap:
        """
        列出全局外部网络

        Returns:
            GlobalForeignNetworkMap 实例
        """
        request = ListGlobalForeignNetworkRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_LIST_GLOBAL_FOREIGN_NETWORK,
            request.SerializeToString()
        )

        response = ListGlobalForeignNetworkResponse()
        response.ParseFromString(response_data)

        return GlobalForeignNetworkMap.from_pb(response)

    def get_foreign_network_summary(self) -> str:
        """
        获取外部网络摘要

        Returns:
            外部网络摘要信息

        Note:
            此方法返回原始 protobuf 数据，需要进一步解析。
        """
        # 需要导入 GetForeignNetworkSummaryRequest/Response
        # 目前返回简化信息
        raise NotImplementedError(
            "GetForeignNetworkSummary 需要 peer_rpc.proto 中的 "
            "RouteForeignNetworkSummary 类型支持"
        )


class PeerManageServiceAsync(AsyncServiceBase):
    """
    PeerManageRpc 异步服务

    提供对等体和路由管理的所有异步方法。
    """

    SERVICE_NAME = "PeerManageRpc"

    # 方法索引常量
    METHOD_LIST_PEER = 1
    METHOD_LIST_ROUTE = 2
    METHOD_DUMP_ROUTE = 3
    METHOD_LIST_FOREIGN_NETWORK = 4
    METHOD_LIST_GLOBAL_FOREIGN_NETWORK = 5
    METHOD_SHOW_NODE_INFO = 6
    METHOD_GET_FOREIGN_NETWORK_SUMMARY = 7

    async def list_peers(self) -> List[Peer]:
        """
        异步列出所有对等体

        Returns:
            Peer 列表
        """
        request = ListPeerRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_LIST_PEER,
            request.SerializeToString()
        )

        response = ListPeerResponse()
        response.ParseFromString(response_data)

        return [Peer.from_pb(peer_info) for peer_info in response.peer_infos]

    async def list_routes(self) -> List[Route]:
        """
        异步列出路由表

        Returns:
            Route 列表
        """
        request = ListRouteRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_LIST_ROUTE,
            request.SerializeToString()
        )

        response = ListRouteResponse()
        response.ParseFromString(response_data)

        return [Route.from_pb(route) for route in response.routes]

    async def get_node_info(self) -> NodeInfo:
        """
        异步获取当前节点信息

        Returns:
            NodeInfo 实例
        """
        request = ShowNodeInfoRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_SHOW_NODE_INFO,
            request.SerializeToString()
        )

        response = ShowNodeInfoResponse()
        response.ParseFromString(response_data)

        return NodeInfo.from_pb(response.node_info)

    async def dump_route(self) -> str:
        """
        异步导出路由详情

        Returns:
            路由详情字符串
        """
        request = DumpRouteRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_DUMP_ROUTE,
            request.SerializeToString()
        )

        response = DumpRouteResponse()
        response.ParseFromString(response_data)

        return response.result

    async def list_foreign_network(
        self,
        include_trusted_keys: bool = False
    ) -> Dict[str, ForeignNetworkEntry]:
        """
        异步列出外部网络

        Args:
            include_trusted_keys: 是否包含可信密钥信息

        Returns:
            外部网络名称到 ForeignNetworkEntry 的映射
        """
        request = ListForeignNetworkRequest()
        self._build_request(request)
        request.include_trusted_keys = include_trusted_keys

        response_data = await self._call_rpc(
            self.METHOD_LIST_FOREIGN_NETWORK,
            request.SerializeToString()
        )

        response = ListForeignNetworkResponse()
        response.ParseFromString(response_data)

        result = {}
        for network_name, entry in response.foreign_networks.items():
            result[network_name] = ForeignNetworkEntry.from_pb(entry, network_name)

        return result

    async def list_global_foreign_network(self) -> GlobalForeignNetworkMap:
        """
        异步列出全局外部网络

        Returns:
            GlobalForeignNetworkMap 实例
        """
        request = ListGlobalForeignNetworkRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_LIST_GLOBAL_FOREIGN_NETWORK,
            request.SerializeToString()
        )

        response = ListGlobalForeignNetworkResponse()
        response.ParseFromString(response_data)

        return GlobalForeignNetworkMap.from_pb(response)

    async def get_foreign_network_summary(self) -> str:
        """
        异步获取外部网络摘要

        Returns:
            外部网络摘要信息

        Note:
            此方法返回原始 protobuf 数据，需要进一步解析。
        """
        raise NotImplementedError(
            "GetForeignNetworkSummary 需要 peer_rpc.proto 中的 "
            "RouteForeignNetworkSummary 类型支持"
        )