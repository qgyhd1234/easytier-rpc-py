"""
VPN 门户数据模型

定义 VPN 门户信息的数据模型。
"""

from dataclasses import dataclass
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from easytier_rpc.proto.api_instance_pb2 import VpnPortalInfo as PbVpnPortalInfo


@dataclass
class VpnPortalInfo:
    """
    VPN 门户信息

    表示 VPN 门户的配置和连接客户端。
    """
    vpn_type: str
    client_config: str
    connected_clients: List[str]

    @staticmethod
    def from_pb(info_pb: 'PbVpnPortalInfo') -> 'VpnPortalInfo':
        """
        从 Protobuf 消息创建

        Args:
            info_pb: Protobuf VpnPortalInfo 消息

        Returns:
            VpnPortalInfo 实例
        """
        return VpnPortalInfo(
            vpn_type=info_pb.vpn_type or "",
            client_config=info_pb.client_config or "",
            connected_clients=list(info_pb.connected_clients) if info_pb.connected_clients else []
        )