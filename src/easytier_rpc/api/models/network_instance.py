"""
网络实例数据模型

定义网络实例管理相关的数据模型。
"""

from dataclasses import dataclass
from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from easytier_rpc.proto.api_manage_pb2 import (
        NetworkMeta as PbNetworkMeta,
        NetworkInstanceRunningInfo as PbNetworkInstanceRunningInfo,
    )
    from easytier_rpc.proto.common_pb2 import UUID


@dataclass
class NetworkMeta:
    """
    网络实例元数据

    表示网络实例的基本元信息。
    """
    inst_id: str
    network_name: str
    instance_name: str
    config_permission: int

    @staticmethod
    def from_pb(meta_pb: 'PbNetworkMeta') -> 'NetworkMeta':
        """
        从 Protobuf 消息创建
        """
        inst_id = ""
        if meta_pb.HasField('inst_id'):
            inst_id = str(meta_pb.inst_id)

        return NetworkMeta(
            inst_id=inst_id,
            network_name=meta_pb.network_name or "",
            instance_name=meta_pb.instance_name or "",
            config_permission=meta_pb.config_permission
        )


@dataclass
class MyNodeInfo:
    """
    本节点信息

    表示网络实例中本节点的信息。
    """
    hostname: str
    version: str
    ipv4: str
    peer_id: int
    listeners: List[str]

    @staticmethod
    def from_pb(info_pb) -> 'MyNodeInfo':
        """
        从 Protobuf 消息创建
        """
        ipv4 = ""
        if info_pb.HasField('virtual_ipv4') and info_pb.virtual_ipv4.HasField('address'):
            ip_int = info_pb.virtual_ipv4.address.addr
            ipv4 = f"{(ip_int >> 24) & 0xFF}.{(ip_int >> 16) & 0xFF}.{(ip_int >> 8) & 0xFF}.{ip_int & 0xFF}"

        return MyNodeInfo(
            hostname=info_pb.hostname or "",
            version=info_pb.version or "",
            ipv4=ipv4,
            peer_id=info_pb.peer_id,
            listeners=list(info_pb.listeners) if info_pb.listeners else []
        )


@dataclass
class NetworkInstanceRunningInfo:
    """
    网络实例运行信息

    表示一个网络实例的完整运行状态。
    """
    dev_name: str
    my_node_info: Optional[MyNodeInfo]
    running: bool
    error_msg: Optional[str]
    events: List[str]

    @staticmethod
    def from_pb(info_pb: 'PbNetworkInstanceRunningInfo') -> 'NetworkInstanceRunningInfo':
        """
        从 Protobuf 消息创建
        """
        my_node_info = None
        if info_pb.HasField('my_node_info'):
            my_node_info = MyNodeInfo.from_pb(info_pb.my_node_info)

        return NetworkInstanceRunningInfo(
            dev_name=info_pb.dev_name or "",
            my_node_info=my_node_info,
            running=info_pb.running,
            error_msg=info_pb.error_msg if info_pb.HasField('error_msg') else None,
            events=list(info_pb.events) if info_pb.events else []
        )


@dataclass
class PortForwardConfig:
    """
    端口转发配置

    表示端口转发的配置信息。
    """
    src_addr: str
    dst_addr: str


@dataclass
class MappedListener:
    """
    映射监听器

    表示一个映射监听器的 URL。
    """
    url: str

    @staticmethod
    def from_pb(listener_pb) -> 'MappedListener':
        """
        从 Protobuf 消息创建
        """
        url = ""
        if listener_pb.HasField('url'):
            url = listener_pb.url.url
        return MappedListener(url=url)