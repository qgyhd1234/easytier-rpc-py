"""
ACL 数据模型

定义 ACL 统计和白名单的数据模型。
"""

from dataclasses import dataclass
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from easytier_rpc.proto.api_instance_pb2 import GetWhitelistResponse as PbGetWhitelistResponse


@dataclass
class AclStats:
    """
    ACL 统计信息

    表示 ACL 规则的统计数据。
    """
    total_rules: int = 0
    active_rules: int = 0
    # 根据 proto 定义扩展其他字段


@dataclass
class Whitelist:
    """
    白名单信息

    表示 TCP 和 UDP 端口白名单。
    """
    tcp_ports: List[str]
    udp_ports: List[str]

    @staticmethod
    def from_pb(resp_pb: 'PbGetWhitelistResponse') -> 'Whitelist':
        """
        从 Protobuf 消息创建

        Args:
            resp_pb: Protobuf GetWhitelistResponse 消息

        Returns:
            Whitelist 实例
        """
        return Whitelist(
            tcp_ports=list(resp_pb.tcp_ports) if resp_pb.tcp_ports else [],
            udp_ports=list(resp_pb.udp_ports) if resp_pb.udp_ports else []
        )