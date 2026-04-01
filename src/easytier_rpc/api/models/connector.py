"""
连接器数据模型

定义连接器和连接器状态的数据模型。
"""

from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from easytier_rpc.proto.api_instance_pb2 import Connector as PbConnector


class ConnectorStatus(Enum):
    """连接器状态枚举"""
    CONNECTED = 0
    DISCONNECTED = 1
    CONNECTING = 2


@dataclass
class Connector:
    """
    连接器信息

    表示一个连接器的 URL 和状态。
    """
    url: str
    status: ConnectorStatus

    @staticmethod
    def from_pb(conn_pb: 'PbConnector') -> 'Connector':
        """
        从 Protobuf 消息创建

        Args:
            conn_pb: Protobuf Connector 消息

        Returns:
            Connector 实例
        """
        url = ""
        if conn_pb.HasField('url'):
            url = conn_pb.url.url

        status = ConnectorStatus(conn_pb.status)
        return Connector(url=url, status=status)