"""
WebClientService 服务模块

提供网络实例管理的 RPC 方法。
"""

from typing import List, Dict, Optional

from easytier_rpc.api.services._base import ManageServiceBase, AsyncManageServiceBase
from easytier_rpc.api.models.network_instance import (
    NetworkMeta,
    NetworkInstanceRunningInfo,
)

from easytier_rpc.proto.api_manage_pb2 import (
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
    NetworkConfig,
)


class WebClientServiceSync(ManageServiceBase):
    """
    WebClientService 同步服务

    提供网络实例生命周期管理的方法。
    """

    SERVICE_NAME = "WebClientService"

    # 方法索引常量
    METHOD_VALIDATE_CONFIG = 1
    METHOD_RUN_NETWORK_INSTANCE = 2
    METHOD_RETAIN_NETWORK_INSTANCE = 3
    METHOD_COLLECT_NETWORK_INFO = 4
    METHOD_LIST_NETWORK_INSTANCE = 5
    METHOD_DELETE_NETWORK_INSTANCE = 6
    METHOD_GET_NETWORK_INSTANCE_CONFIG = 7
    METHOD_LIST_NETWORK_INSTANCE_META = 8

    def validate_config(self, config: NetworkConfig) -> str:
        """
        验证网络配置

        Args:
            config: 网络配置

        Returns:
            TOML 格式的配置字符串
        """
        request = ValidateConfigRequest()
        request.config.CopyFrom(config)

        response_data = self._call_rpc(
            self.METHOD_VALIDATE_CONFIG,
            request.SerializeToString()
        )

        response = ValidateConfigResponse()
        response.ParseFromString(response_data)

        return response.toml_config

    def run_network_instance(
        self,
        inst_id: bytes,
        config: NetworkConfig,
        overwrite: bool = False
    ) -> bytes:
        """
        运行网络实例

        Args:
            inst_id: 实例 ID (UUID bytes)
            config: 网络配置
            overwrite: 是否覆盖现有实例

        Returns:
            实例 ID
        """
        request = RunNetworkInstanceRequest()
        request.inst_id = inst_id
        request.config.CopyFrom(config)
        request.overwrite = overwrite

        response_data = self._call_rpc(
            self.METHOD_RUN_NETWORK_INSTANCE,
            request.SerializeToString()
        )

        response = RunNetworkInstanceResponse()
        response.ParseFromString(response_data)

        return response.inst_id

    def retain_network_instance(self, inst_ids: List[bytes]) -> List[bytes]:
        """
        保留指定网络实例，删除其他实例

        Args:
            inst_ids: 要保留的实例 ID 列表

        Returns:
            保留的实例 ID 列表
        """
        request = RetainNetworkInstanceRequest()
        request.inst_ids.extend(inst_ids)

        response_data = self._call_rpc(
            self.METHOD_RETAIN_NETWORK_INSTANCE,
            request.SerializeToString()
        )

        response = RetainNetworkInstanceResponse()
        response.ParseFromString(response_data)

        return list(response.remain_inst_ids)

    def collect_network_info(
        self,
        inst_ids: List[bytes] = None
    ) -> Dict[str, NetworkInstanceRunningInfo]:
        """
        收集网络实例运行信息

        Args:
            inst_ids: 实例 ID 列表（可选，默认收集所有）

        Returns:
            实例 ID 到运行信息的映射
        """
        request = CollectNetworkInfoRequest()
        if inst_ids:
            request.inst_ids.extend(inst_ids)

        response_data = self._call_rpc(
            self.METHOD_COLLECT_NETWORK_INFO,
            request.SerializeToString()
        )

        response = CollectNetworkInfoResponse()
        response.ParseFromString(response_data)

        result = {}
        for inst_id, info in response.info.map.items():
            result[inst_id] = NetworkInstanceRunningInfo.from_pb(info)

        return result

    def list_network_instances(self) -> List[bytes]:
        """
        列出所有网络实例

        Returns:
            实例 ID 列表
        """
        request = ListNetworkInstanceRequest()

        response_data = self._call_rpc(
            self.METHOD_LIST_NETWORK_INSTANCE,
            request.SerializeToString()
        )

        response = ListNetworkInstanceResponse()
        response.ParseFromString(response_data)

        return list(response.inst_ids)

    def delete_network_instance(self, inst_ids: List[bytes]) -> List[bytes]:
        """
        删除网络实例

        Args:
            inst_ids: 要删除的实例 ID 列表

        Returns:
            剩余的实例 ID 列表
        """
        request = DeleteNetworkInstanceRequest()
        request.inst_ids.extend(inst_ids)

        response_data = self._call_rpc(
            self.METHOD_DELETE_NETWORK_INSTANCE,
            request.SerializeToString()
        )

        response = DeleteNetworkInstanceResponse()
        response.ParseFromString(response_data)

        return list(response.remain_inst_ids)

    def get_network_instance_config(self, inst_id: bytes) -> NetworkConfig:
        """
        获取网络实例配置

        Args:
            inst_id: 实例 ID

        Returns:
            NetworkConfig 实例
        """
        request = GetNetworkInstanceConfigRequest()
        request.inst_id = inst_id

        response_data = self._call_rpc(
            self.METHOD_GET_NETWORK_INSTANCE_CONFIG,
            request.SerializeToString()
        )

        response = GetNetworkInstanceConfigResponse()
        response.ParseFromString(response_data)

        return response.config

    def list_network_instance_meta(
        self,
        inst_ids: List[bytes] = None
    ) -> List[NetworkMeta]:
        """
        列出网络实例元数据

        Args:
            inst_ids: 实例 ID 列表（可选）

        Returns:
            NetworkMeta 列表
        """
        request = ListNetworkInstanceMetaRequest()
        if inst_ids:
            request.inst_ids.extend(inst_ids)

        response_data = self._call_rpc(
            self.METHOD_LIST_NETWORK_INSTANCE_META,
            request.SerializeToString()
        )

        response = ListNetworkInstanceMetaResponse()
        response.ParseFromString(response_data)

        return [NetworkMeta.from_pb(meta) for meta in response.metas]


class WebClientServiceAsync(AsyncManageServiceBase):
    """
    WebClientService 异步服务

    提供网络实例生命周期管理的异步方法。
    """

    SERVICE_NAME = "WebClientService"

    # 方法索引常量
    METHOD_VALIDATE_CONFIG = 1
    METHOD_RUN_NETWORK_INSTANCE = 2
    METHOD_RETAIN_NETWORK_INSTANCE = 3
    METHOD_COLLECT_NETWORK_INFO = 4
    METHOD_LIST_NETWORK_INSTANCE = 5
    METHOD_DELETE_NETWORK_INSTANCE = 6
    METHOD_GET_NETWORK_INSTANCE_CONFIG = 7
    METHOD_LIST_NETWORK_INSTANCE_META = 8

    async def validate_config(self, config: NetworkConfig) -> str:
        """异步验证网络配置"""
        request = ValidateConfigRequest()
        request.config.CopyFrom(config)

        response_data = await self._call_rpc(
            self.METHOD_VALIDATE_CONFIG,
            request.SerializeToString()
        )

        response = ValidateConfigResponse()
        response.ParseFromString(response_data)

        return response.toml_config

    async def run_network_instance(
        self,
        inst_id: bytes,
        config: NetworkConfig,
        overwrite: bool = False
    ) -> bytes:
        """异步运行网络实例"""
        request = RunNetworkInstanceRequest()
        request.inst_id = inst_id
        request.config.CopyFrom(config)
        request.overwrite = overwrite

        response_data = await self._call_rpc(
            self.METHOD_RUN_NETWORK_INSTANCE,
            request.SerializeToString()
        )

        response = RunNetworkInstanceResponse()
        response.ParseFromString(response_data)

        return response.inst_id

    async def retain_network_instance(self, inst_ids: List[bytes]) -> List[bytes]:
        """异步保留网络实例"""
        request = RetainNetworkInstanceRequest()
        request.inst_ids.extend(inst_ids)

        response_data = await self._call_rpc(
            self.METHOD_RETAIN_NETWORK_INSTANCE,
            request.SerializeToString()
        )

        response = RetainNetworkInstanceResponse()
        response.ParseFromString(response_data)

        return list(response.remain_inst_ids)

    async def collect_network_info(
        self,
        inst_ids: List[bytes] = None
    ) -> Dict[str, NetworkInstanceRunningInfo]:
        """异步收集网络实例运行信息"""
        request = CollectNetworkInfoRequest()
        if inst_ids:
            request.inst_ids.extend(inst_ids)

        response_data = await self._call_rpc(
            self.METHOD_COLLECT_NETWORK_INFO,
            request.SerializeToString()
        )

        response = CollectNetworkInfoResponse()
        response.ParseFromString(response_data)

        result = {}
        for inst_id, info in response.info.map.items():
            result[inst_id] = NetworkInstanceRunningInfo.from_pb(info)

        return result

    async def list_network_instances(self) -> List[bytes]:
        """异步列出所有网络实例"""
        request = ListNetworkInstanceRequest()

        response_data = await self._call_rpc(
            self.METHOD_LIST_NETWORK_INSTANCE,
            request.SerializeToString()
        )

        response = ListNetworkInstanceResponse()
        response.ParseFromString(response_data)

        return list(response.inst_ids)

    async def delete_network_instance(self, inst_ids: List[bytes]) -> List[bytes]:
        """异步删除网络实例"""
        request = DeleteNetworkInstanceRequest()
        request.inst_ids.extend(inst_ids)

        response_data = await self._call_rpc(
            self.METHOD_DELETE_NETWORK_INSTANCE,
            request.SerializeToString()
        )

        response = DeleteNetworkInstanceResponse()
        response.ParseFromString(response_data)

        return list(response.remain_inst_ids)

    async def get_network_instance_config(self, inst_id: bytes) -> NetworkConfig:
        """异步获取网络实例配置"""
        request = GetNetworkInstanceConfigRequest()
        request.inst_id = inst_id

        response_data = await self._call_rpc(
            self.METHOD_GET_NETWORK_INSTANCE_CONFIG,
            request.SerializeToString()
        )

        response = GetNetworkInstanceConfigResponse()
        response.ParseFromString(response_data)

        return response.config

    async def list_network_instance_meta(
        self,
        inst_ids: List[bytes] = None
    ) -> List[NetworkMeta]:
        """异步列出网络实例元数据"""
        request = ListNetworkInstanceMetaRequest()
        if inst_ids:
            request.inst_ids.extend(inst_ids)

        response_data = await self._call_rpc(
            self.METHOD_LIST_NETWORK_INSTANCE_META,
            request.SerializeToString()
        )

        response = ListNetworkInstanceMetaResponse()
        response.ParseFromString(response_data)

        return [NetworkMeta.from_pb(meta) for meta in response.metas]