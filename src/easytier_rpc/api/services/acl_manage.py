"""
AclManageRpc 服务模块

提供 ACL 规则管理的 RPC 方法。
"""

from easytier_rpc.api.services._base import ServiceBase, AsyncServiceBase
from easytier_rpc.api.models.acl import AclStats, Whitelist

from easytier_rpc.proto.api_instance_pb2 import (
    GetAclStatsRequest,
    GetAclStatsResponse,
    GetWhitelistRequest,
    GetWhitelistResponse,
)


class AclManageServiceSync(ServiceBase):
    """
    AclManageRpc 同步服务

    提供 ACL 规则管理的方法。
    """

    SERVICE_NAME = "AclManageRpc"

    # 方法索引常量
    METHOD_GET_ACL_STATS = 1
    METHOD_GET_WHITELIST = 2

    def get_acl_stats(self) -> AclStats:
        """
        获取 ACL 统计信息

        Returns:
            AclStats 实例
        """
        request = GetAclStatsRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_GET_ACL_STATS,
            request.SerializeToString()
        )

        response = GetAclStatsResponse()
        response.ParseFromString(response_data)

        # 从 acl_stats 字段提取信息
        stats = AclStats()
        if response.HasField('acl_stats'):
            # 根据 acl.proto 定义解析
            # 目前返回简化信息
            pass
        return stats

    def get_whitelist(self) -> Whitelist:
        """
        获取白名单信息

        Returns:
            Whitelist 实例
        """
        request = GetWhitelistRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_GET_WHITELIST,
            request.SerializeToString()
        )

        response = GetWhitelistResponse()
        response.ParseFromString(response_data)

        return Whitelist.from_pb(response)


class AclManageServiceAsync(AsyncServiceBase):
    """
    AclManageRpc 异步服务

    提供 ACL 规则管理的异步方法。
    """

    SERVICE_NAME = "AclManageRpc"

    # 方法索引常量
    METHOD_GET_ACL_STATS = 1
    METHOD_GET_WHITELIST = 2

    async def get_acl_stats(self) -> AclStats:
        """
        异步获取 ACL 统计信息

        Returns:
            AclStats 实例
        """
        request = GetAclStatsRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_GET_ACL_STATS,
            request.SerializeToString()
        )

        response = GetAclStatsResponse()
        response.ParseFromString(response_data)

        stats = AclStats()
        if response.HasField('acl_stats'):
            pass
        return stats

    async def get_whitelist(self) -> Whitelist:
        """
        异步获取白名单信息

        Returns:
            Whitelist 实例
        """
        request = GetWhitelistRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_GET_WHITELIST,
            request.SerializeToString()
        )

        response = GetWhitelistResponse()
        response.ParseFromString(response_data)

        return Whitelist.from_pb(response)