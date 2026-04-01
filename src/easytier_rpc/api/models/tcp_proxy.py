"""
TCP 代理数据模型

定义 TCP 代理条目的数据模型。
"""

from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from easytier_rpc.proto.api_instance_pb2 import TcpProxyEntry as PbTcpProxyEntry


class TcpProxyEntryState(Enum):
    """TCP 代理条目状态枚举"""
    ACTIVE = 0
    INACTIVE = 1
    ERROR = 2


class TcpProxyEntryTransportType(Enum):
    """TCP 代理传输类型枚举"""
    TCP = 0
    KCP = 1
    QUIC = 2


@dataclass
class TcpProxyEntry:
    """
    TCP 代理条目

    表示一个 TCP 代理连接的详细信息。
    """
    src_addr: str
    dst_addr: str
    start_time: int
    state: TcpProxyEntryState
    transport_type: TcpProxyEntryTransportType

    @staticmethod
    def from_pb(entry_pb: 'PbTcpProxyEntry') -> 'TcpProxyEntry':
        """
        从 Protobuf 消息创建

        Args:
            entry_pb: Protobuf TcpProxyEntry 消息

        Returns:
            TcpProxyEntry 实例
        """
        src_addr = ""
        if entry_pb.HasField('src'):
            src_addr = f"{entry_pb.src.ip}:{entry_pb.src.port}"

        dst_addr = ""
        if entry_pb.HasField('dst'):
            dst_addr = f"{entry_pb.dst.ip}:{entry_pb.dst.port}"

        return TcpProxyEntry(
            src_addr=src_addr,
            dst_addr=dst_addr,
            start_time=entry_pb.start_time,
            state=TcpProxyEntryState(entry_pb.state),
            transport_type=TcpProxyEntryTransportType(entry_pb.transport_type)
        )