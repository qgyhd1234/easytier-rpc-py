"""
CredentialManageRpc 服务模块

提供凭证管理的 RPC 方法。
"""

from typing import List, Optional

from easytier_rpc.api.services._base import ServiceBase, AsyncServiceBase
from easytier_rpc.api.models.credential import CredentialInfo, GeneratedCredential

from easytier_rpc.proto.api_instance_pb2 import (
    GenerateCredentialRequest,
    GenerateCredentialResponse,
    RevokeCredentialRequest,
    RevokeCredentialResponse,
    ListCredentialsRequest,
    ListCredentialsResponse,
)


class CredentialManageServiceSync(ServiceBase):
    """
    CredentialManageRpc 同步服务

    提供凭证管理的方法。
    """

    SERVICE_NAME = "CredentialManageRpc"

    # 方法索引常量
    METHOD_GENERATE_CREDENTIAL = 1
    METHOD_REVOKE_CREDENTIAL = 2
    METHOD_LIST_CREDENTIALS = 3

    def generate_credential(
        self,
        groups: List[str] = None,
        allow_relay: bool = False,
        allowed_proxy_cidrs: List[str] = None,
        ttl_seconds: int = 3600,
        credential_id: Optional[str] = None
    ) -> GeneratedCredential:
        """
        生成凭证

        Args:
            groups: ACL 组列表
            allow_relay: 是否允许通过凭证节点中继
            allowed_proxy_cidrs: 允许的代理 CIDR 列表
            ttl_seconds: 凭证有效期（秒）
            credential_id: 用户指定的凭证 ID（可选）

        Returns:
            GeneratedCredential 实例
        """
        request = GenerateCredentialRequest()
        self._build_request(request)

        if groups:
            request.groups.extend(groups)
        request.allow_relay = allow_relay
        if allowed_proxy_cidrs:
            request.allowed_proxy_cidrs.extend(allowed_proxy_cidrs)
        request.ttl_seconds = ttl_seconds
        if credential_id:
            request.credential_id = credential_id

        response_data = self._call_rpc(
            self.METHOD_GENERATE_CREDENTIAL,
            request.SerializeToString()
        )

        response = GenerateCredentialResponse()
        response.ParseFromString(response_data)

        return GeneratedCredential.from_pb(response)

    def revoke_credential(self, credential_id: str) -> bool:
        """
        撤销凭证

        Args:
            credential_id: 要撤销的凭证 ID

        Returns:
            是否成功撤销
        """
        request = RevokeCredentialRequest()
        self._build_request(request)
        request.credential_id = credential_id

        response_data = self._call_rpc(
            self.METHOD_REVOKE_CREDENTIAL,
            request.SerializeToString()
        )

        response = RevokeCredentialResponse()
        response.ParseFromString(response_data)

        return response.success

    def list_credentials(self) -> List[CredentialInfo]:
        """
        列出所有凭证

        Returns:
            CredentialInfo 列表
        """
        request = ListCredentialsRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_LIST_CREDENTIALS,
            request.SerializeToString()
        )

        response = ListCredentialsResponse()
        response.ParseFromString(response_data)

        return [CredentialInfo.from_pb(info) for info in response.credentials]


class CredentialManageServiceAsync(AsyncServiceBase):
    """
    CredentialManageRpc 异步服务

    提供凭证管理的异步方法。
    """

    SERVICE_NAME = "CredentialManageRpc"

    # 方法索引常量
    METHOD_GENERATE_CREDENTIAL = 1
    METHOD_REVOKE_CREDENTIAL = 2
    METHOD_LIST_CREDENTIALS = 3

    async def generate_credential(
        self,
        groups: List[str] = None,
        allow_relay: bool = False,
        allowed_proxy_cidrs: List[str] = None,
        ttl_seconds: int = 3600,
        credential_id: Optional[str] = None
    ) -> GeneratedCredential:
        """
        异步生成凭证

        Args:
            groups: ACL 组列表
            allow_relay: 是否允许通过凭证节点中继
            allowed_proxy_cidrs: 允许的代理 CIDR 列表
            ttl_seconds: 凭证有效期（秒）
            credential_id: 用户指定的凭证 ID（可选）

        Returns:
            GeneratedCredential 实例
        """
        request = GenerateCredentialRequest()
        self._build_request(request)

        if groups:
            request.groups.extend(groups)
        request.allow_relay = allow_relay
        if allowed_proxy_cidrs:
            request.allowed_proxy_cidrs.extend(allowed_proxy_cidrs)
        request.ttl_seconds = ttl_seconds
        if credential_id:
            request.credential_id = credential_id

        response_data = await self._call_rpc(
            self.METHOD_GENERATE_CREDENTIAL,
            request.SerializeToString()
        )

        response = GenerateCredentialResponse()
        response.ParseFromString(response_data)

        return GeneratedCredential.from_pb(response)

    async def revoke_credential(self, credential_id: str) -> bool:
        """
        异步撤销凭证

        Args:
            credential_id: 要撤销的凭证 ID

        Returns:
            是否成功撤销
        """
        request = RevokeCredentialRequest()
        self._build_request(request)
        request.credential_id = credential_id

        response_data = await self._call_rpc(
            self.METHOD_REVOKE_CREDENTIAL,
            request.SerializeToString()
        )

        response = RevokeCredentialResponse()
        response.ParseFromString(response_data)

        return response.success

    async def list_credentials(self) -> List[CredentialInfo]:
        """
        异步列出所有凭证

        Returns:
            CredentialInfo 列表
        """
        request = ListCredentialsRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_LIST_CREDENTIALS,
            request.SerializeToString()
        )

        response = ListCredentialsResponse()
        response.ParseFromString(response_data)

        return [CredentialInfo.from_pb(info) for info in response.credentials]