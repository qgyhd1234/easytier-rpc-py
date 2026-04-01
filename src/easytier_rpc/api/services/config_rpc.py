"""
ConfigRpc 服务模块

提供配置管理的 RPC 方法。
"""

from easytier_rpc.api.services._base import ServiceBase, AsyncServiceBase

from easytier_rpc.proto.api_config_pb2 import (
    PatchConfigRequest,
    PatchConfigResponse,
    GetConfigRequest,
    GetConfigResponse,
    InstanceConfigPatch,
)
from easytier_rpc.proto.api_manage_pb2 import NetworkConfig


class ConfigServiceSync(ServiceBase):
    """
    ConfigRpc 同步服务

    提供配置管理的方法。
    """

    SERVICE_NAME = "ConfigRpc"

    # 方法索引常量
    METHOD_PATCH_CONFIG = 1
    METHOD_GET_CONFIG = 2

    def patch_config(self, patch: InstanceConfigPatch) -> None:
        """
        修补网络实例配置

        Args:
            patch: 配置修补请求 (Protobuf InstanceConfigPatch)
        """
        request = PatchConfigRequest()
        self._build_request(request)
        request.patch.CopyFrom(patch)

        response_data = self._call_rpc(
            self.METHOD_PATCH_CONFIG,
            request.SerializeToString()
        )

        response = PatchConfigResponse()
        response.ParseFromString(response_data)

    def get_config(self) -> NetworkConfig:
        """
        获取网络实例配置

        Returns:
            NetworkConfig 实例
        """
        request = GetConfigRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_GET_CONFIG,
            request.SerializeToString()
        )

        response = GetConfigResponse()
        response.ParseFromString(response_data)

        return response.config


class ConfigServiceAsync(AsyncServiceBase):
    """
    ConfigRpc 异步服务

    提供配置管理的异步方法。
    """

    SERVICE_NAME = "ConfigRpc"

    # 方法索引常量
    METHOD_PATCH_CONFIG = 1
    METHOD_GET_CONFIG = 2

    async def patch_config(self, patch: InstanceConfigPatch) -> None:
        """异步修补网络实例配置"""
        request = PatchConfigRequest()
        self._build_request(request)
        request.patch.CopyFrom(patch)

        response_data = await self._call_rpc(
            self.METHOD_PATCH_CONFIG,
            request.SerializeToString()
        )

        response = PatchConfigResponse()
        response.ParseFromString(response_data)

    async def get_config(self) -> NetworkConfig:
        """异步获取网络实例配置"""
        request = GetConfigRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_GET_CONFIG,
            request.SerializeToString()
        )

        response = GetConfigResponse()
        response.ParseFromString(response_data)

        return response.config