"""
ConnectorManageRpc 服务模块

提供连接器管理的 RPC 方法。
"""

from typing import List

from easytier_rpc.api.services._base import ServiceBase, AsyncServiceBase
from easytier_rpc.api.models.connector import Connector

from easytier_rpc.proto.api_instance_pb2 import (
    ListConnectorRequest,
    ListConnectorResponse,
)


class ConnectorManageServiceSync(ServiceBase):
    """
    ConnectorManageRpc 同步服务

    提供连接器管理的方法。
    """

    SERVICE_NAME = "ConnectorManageRpc"

    # 方法索引常量
    METHOD_LIST_CONNECTOR = 1

    def list_connectors(self) -> List[Connector]:
        """
        列出所有连接器

        Returns:
            Connector 列表
        """
        request = ListConnectorRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_LIST_CONNECTOR,
            request.SerializeToString()
        )

        response = ListConnectorResponse()
        response.ParseFromString(response_data)

        return [Connector.from_pb(connector) for connector in response.connectors]


class ConnectorManageServiceAsync(AsyncServiceBase):
    """
    ConnectorManageRpc 异步服务

    提供连接器管理的异步方法。
    """

    SERVICE_NAME = "ConnectorManageRpc"

    # 方法索引常量
    METHOD_LIST_CONNECTOR = 1

    async def list_connectors(self) -> List[Connector]:
        """
        异步列出所有连接器

        Returns:
            Connector 列表
        """
        request = ListConnectorRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_LIST_CONNECTOR,
            request.SerializeToString()
        )

        response = ListConnectorResponse()
        response.ParseFromString(response_data)

        return [Connector.from_pb(connector) for connector in response.connectors]