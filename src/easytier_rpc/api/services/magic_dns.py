"""
MagicDnsServerRpc 服务模块

提供 Magic DNS 管理的 RPC 方法。
"""

from typing import List

from easytier_rpc.api.services._base import ServiceBase, AsyncServiceBase
from easytier_rpc.api.models.dns import DnsRecordsMap

from easytier_rpc.proto.magic_dns_pb2 import (
    HandshakeRequest,
    HandshakeResponse,
    UpdateDnsRecordRequest,
    GetDnsRecordResponse,
)
from easytier_rpc.proto.common_pb2 import Void
from easytier_rpc.proto.api_instance_pb2 import Route as PbRoute


class MagicDnsServiceSync(ServiceBase):
    """
    MagicDnsServerRpc 同步服务

    提供 Magic DNS 管理的方法。
    """

    SERVICE_NAME = "MagicDnsServerRpc"

    # 方法索引常量
    METHOD_HANDSHAKE = 1
    METHOD_HEARTBEAT = 2
    METHOD_UPDATE_DNS_RECORD = 3
    METHOD_GET_DNS_RECORD = 4

    def handshake(self) -> bool:
        """
        与 DNS 服务器建立连接握手

        Returns:
            是否成功握手
        """
        request = HandshakeRequest()

        response_data = self._call_rpc(
            self.METHOD_HANDSHAKE,
            request.SerializeToString()
        )

        response = HandshakeResponse()
        response.ParseFromString(response_data)

        return True

    def heartbeat(self) -> bool:
        """
        发送心跳保持连接活跃

        Returns:
            是否成功
        """
        request = Void()

        response_data = self._call_rpc(
            self.METHOD_HEARTBEAT,
            request.SerializeToString()
        )

        response = Void()
        response.ParseFromString(response_data)

        return True

    def update_dns_record(
        self,
        zone: str,
        routes: List[PbRoute]
    ) -> None:
        """
        更新 DNS 记录

        Args:
            zone: DNS 区域名称
            routes: 路由信息列表 (Protobuf Route)
        """
        request = UpdateDnsRecordRequest()
        request.zone = zone
        request.routes.extend(routes)

        response_data = self._call_rpc(
            self.METHOD_UPDATE_DNS_RECORD,
            request.SerializeToString()
        )

        response = Void()
        response.ParseFromString(response_data)

    def get_dns_record(self) -> DnsRecordsMap:
        """
        获取当前 DNS 记录

        Returns:
            DnsRecordsMap 实例
        """
        request = Void()

        response_data = self._call_rpc(
            self.METHOD_GET_DNS_RECORD,
            request.SerializeToString()
        )

        response = GetDnsRecordResponse()
        response.ParseFromString(response_data)

        return DnsRecordsMap.from_pb(response)


class MagicDnsServiceAsync(AsyncServiceBase):
    """
    MagicDnsServerRpc 异步服务

    提供 Magic DNS 管理的异步方法。
    """

    SERVICE_NAME = "MagicDnsServerRpc"

    # 方法索引常量
    METHOD_HANDSHAKE = 1
    METHOD_HEARTBEAT = 2
    METHOD_UPDATE_DNS_RECORD = 3
    METHOD_GET_DNS_RECORD = 4

    async def handshake(self) -> bool:
        """异步建立连接握手"""
        request = HandshakeRequest()

        response_data = await self._call_rpc(
            self.METHOD_HANDSHAKE,
            request.SerializeToString()
        )

        response = HandshakeResponse()
        response.ParseFromString(response_data)

        return True

    async def heartbeat(self) -> bool:
        """异步发送心跳"""
        request = Void()

        response_data = await self._call_rpc(
            self.METHOD_HEARTBEAT,
            request.SerializeToString()
        )

        response = Void()
        response.ParseFromString(response_data)

        return True

    async def update_dns_record(
        self,
        zone: str,
        routes: List[PbRoute]
    ) -> None:
        """异步更新 DNS 记录"""
        request = UpdateDnsRecordRequest()
        request.zone = zone
        request.routes.extend(routes)

        response_data = await self._call_rpc(
            self.METHOD_UPDATE_DNS_RECORD,
            request.SerializeToString()
        )

        response = Void()
        response.ParseFromString(response_data)

    async def get_dns_record(self) -> DnsRecordsMap:
        """异步获取 DNS 记录"""
        request = Void()

        response_data = await self._call_rpc(
            self.METHOD_GET_DNS_RECORD,
            request.SerializeToString()
        )

        response = GetDnsRecordResponse()
        response.ParseFromString(response_data)

        return DnsRecordsMap.from_pb(response)