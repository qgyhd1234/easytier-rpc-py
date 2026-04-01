"""
MappedListenerManageRpc 服务模块

提供映射监听器管理的 RPC 方法。
"""

from typing import List

from easytier_rpc.api.services._base import ServiceBase, AsyncServiceBase
from easytier_rpc.api.models.network_instance import MappedListener

from easytier_rpc.proto.api_instance_pb2 import (
    ListMappedListenerRequest,
    ListMappedListenerResponse,
    MappedListener as PbMappedListener,
)


class MappedListenerServiceSync(ServiceBase):
    """
    MappedListenerManageRpc 同步服务

    提供映射监听器管理的方法。
    """

    SERVICE_NAME = "MappedListenerManageRpc"

    # 方法索引常量
    METHOD_LIST_MAPPED_LISTENER = 1

    def list_mapped_listeners(self) -> List[MappedListener]:
        """
        列出所有映射监听器

        Returns:
            MappedListener 列表
        """
        request = ListMappedListenerRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_LIST_MAPPED_LISTENER,
            request.SerializeToString()
        )

        response = ListMappedListenerResponse()
        response.ParseFromString(response_data)

        return [
            MappedListener.from_pb(listener)
            for listener in response.mappedlisteners
        ]


class MappedListenerServiceAsync(AsyncServiceBase):
    """
    MappedListenerManageRpc 异步服务

    提供映射监听器管理的异步方法。
    """

    SERVICE_NAME = "MappedListenerManageRpc"

    # 方法索引常量
    METHOD_LIST_MAPPED_LISTENER = 1

    async def list_mapped_listeners(self) -> List[MappedListener]:
        """
        异步列出所有映射监听器

        Returns:
            MappedListener 列表
        """
        request = ListMappedListenerRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_LIST_MAPPED_LISTENER,
            request.SerializeToString()
        )

        response = ListMappedListenerResponse()
        response.ParseFromString(response_data)

        return [
            MappedListener.from_pb(listener)
            for listener in response.mappedlisteners
        ]