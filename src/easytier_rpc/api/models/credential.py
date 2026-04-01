"""
凭证数据模型

定义凭证管理和生成的数据模型。
"""

from dataclasses import dataclass
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from easytier_rpc.proto.api_instance_pb2 import (
        CredentialInfo as PbCredentialInfo,
        GenerateCredentialResponse as PbGenerateCredentialResponse,
    )


@dataclass
class CredentialInfo:
    """
    凭证信息

    表示一个凭证的详细信息。
    """
    credential_id: str
    groups: List[str]
    allow_relay: bool
    expiry_unix: int
    allowed_proxy_cidrs: List[str]

    @staticmethod
    def from_pb(info_pb: 'PbCredentialInfo') -> 'CredentialInfo':
        """
        从 Protobuf 消息创建

        Args:
            info_pb: Protobuf CredentialInfo 消息

        Returns:
            CredentialInfo 实例
        """
        return CredentialInfo(
            credential_id=info_pb.credential_id or "",
            groups=list(info_pb.groups) if info_pb.groups else [],
            allow_relay=info_pb.allow_relay,
            expiry_unix=info_pb.expiry_unix,
            allowed_proxy_cidrs=list(info_pb.allowed_proxy_cidrs) if info_pb.allowed_proxy_cidrs else []
        )


@dataclass
class GeneratedCredential:
    """
    生成的凭证

    表示新生成的凭证 ID 和密钥。
    """
    credential_id: str
    credential_secret: str

    @staticmethod
    def from_pb(resp_pb: 'PbGenerateCredentialResponse') -> 'GeneratedCredential':
        """
        从 Protobuf 消息创建

        Args:
            resp_pb: Protobuf GenerateCredentialResponse 消息

        Returns:
            GeneratedCredential 实例
        """
        return GeneratedCredential(
            credential_id=resp_pb.credential_id or "",
            credential_secret=resp_pb.credential_secret or ""
        )