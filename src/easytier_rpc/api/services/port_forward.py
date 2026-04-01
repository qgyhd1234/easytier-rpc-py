"""
PortForwardManageRpc 服务模块

提供端口转发管理的 RPC 方法。
"""

from typing import List

from easytier_rpc.api.services._base import ServiceBase, AsyncServiceBase
from easytier_rpc.api.models.network_instance import PortForwardConfig

from easytier_rpc.proto.api_instance_pb2 import (
    ListPortForwardRequest,
    ListPortForwardResponse,
)


class PortForwardServiceSync(ServiceBase):
    """
    PortForwardManageRpc 同步服务

    提供端口转发管理的方法。
    """

    SERVICE_NAME = "PortForwardManageRpc"

    # 方法索引常量
    METHOD_LIST_PORT_FORWARD = 1

    def list_port_forwards(self) -> List[PortForwardConfig]:
        """
        列出所有端口转发配置

        Returns:
            PortForwardConfig 列表
        """
        request = ListPortForwardRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_LIST_PORT_FORWARD,
            request.SerializeToString()
        )

        response = ListPortForwardResponse()
        response.ParseFromString(response_data)

        result = []
        for cfg in response.cfgs:
            src_addr = ""
            dst_addr = ""
            if cfg.HasField('source'):
                src_addr = f"{cfg.source.ip}:{cfg.source.port}"
            if cfg.HasField('destination'):
                dst_addr = f"{cfg.destination.ip}:{cfg.destination.port}"
            result.append(PortForwardConfig(src_addr=src_addr, dst_addr=dst_addr))

        return result


class PortForwardServiceAsync(AsyncServiceBase):
    """
    PortForwardManageRpc 异步服务

    提供端口转发管理的异步方法。
    """

    SERVICE_NAME = "PortForwardManageRpc"

    # 方法索引常量
    METHOD_LIST_PORT_FORWARD = 1

    async def list_port_forwards(self) -> List[PortForwardConfig]:
        """
        异步列出所有端口转发配置

        Returns:
            PortForwardConfig 列表
        """
        request = ListPortForwardRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_LIST_PORT_FORWARD,
            request.SerializeToString()
        )

        response = ListPortForwardResponse()
        response.ParseFromString(response_data)

        result = []
        for cfg in response.cfgs:
            src_addr = ""
            dst_addr = ""
            if cfg.HasField('source'):
                src_addr = f"{cfg.source.ip}:{cfg.source.port}"
            if cfg.HasField('destination'):
                dst_addr = f"{cfg.destination.ip}:{cfg.destination.port}"
            result.append(PortForwardConfig(src_addr=src_addr, dst_addr=dst_addr))

        return result