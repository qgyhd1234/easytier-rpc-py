"""
VpnPortalRpc 服务模块

提供 VPN 门户信息获取的 RPC 方法。
"""

from easytier_rpc.api.services._base import ServiceBase, AsyncServiceBase
from easytier_rpc.api.models.vpn_portal import VpnPortalInfo

from easytier_rpc.proto.api_instance_pb2 import (
    GetVpnPortalInfoRequest,
    GetVpnPortalInfoResponse,
)


class VpnPortalServiceSync(ServiceBase):
    """
    VpnPortalRpc 同步服务

    提供 VPN 门户信息获取的方法。
    """

    SERVICE_NAME = "VpnPortalRpc"

    # 方法索引常量
    METHOD_GET_VPN_PORTAL_INFO = 1

    def get_vpn_portal_info(self) -> VpnPortalInfo:
        """
        获取 VPN 门户信息

        Returns:
            VpnPortalInfo 实例
        """
        request = GetVpnPortalInfoRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_GET_VPN_PORTAL_INFO,
            request.SerializeToString()
        )

        response = GetVpnPortalInfoResponse()
        response.ParseFromString(response_data)

        return VpnPortalInfo.from_pb(response.vpn_portal_info)


class VpnPortalServiceAsync(AsyncServiceBase):
    """
    VpnPortalRpc 异步服务

    提供 VPN 门户信息获取的异步方法。
    """

    SERVICE_NAME = "VpnPortalRpc"

    # 方法索引常量
    METHOD_GET_VPN_PORTAL_INFO = 1

    async def get_vpn_portal_info(self) -> VpnPortalInfo:
        """
        异步获取 VPN 门户信息

        Returns:
            VpnPortalInfo 实例
        """
        request = GetVpnPortalInfoRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_GET_VPN_PORTAL_INFO,
            request.SerializeToString()
        )

        response = GetVpnPortalInfoResponse()
        response.ParseFromString(response_data)

        return VpnPortalInfo.from_pb(response.vpn_portal_info)