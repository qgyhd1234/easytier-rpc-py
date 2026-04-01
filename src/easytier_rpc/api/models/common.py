"""
通用数据模型

定义对等体、路由、节点等核心数据模型。
"""

from dataclasses import dataclass
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from easytier_rpc.proto import PeerInfo, PeerConnInfo, Route as PbRoute, NodeInfo as PbNodeInfo


@dataclass
class PeerConnection:
    """
    对等体连接信息

    表示与对等体的单个连接。
    """
    conn_id: str
    tunnel_type: str
    latency_ms: float
    rx_bytes: int
    tx_bytes: int
    rx_packets: int = 0
    tx_packets: int = 0
    loss_rate: float = 0.0
    is_client: bool = False
    network_name: str = ""
    features: List[str] = None

    def __post_init__(self):
        if self.features is None:
            self.features = []

    @staticmethod
    def from_pb(conn_pb: 'PeerConnInfo') -> 'PeerConnection':
        """
        从 Protobuf 消息创建

        Args:
            conn_pb: Protobuf PeerConnInfo 消息

        Returns:
            PeerConnection 实例
        """
        tunnel_type = "unknown"
        if conn_pb.HasField('tunnel'):
            tunnel_type = conn_pb.tunnel.tunnel_type

        latency_ms = 0.0
        rx_bytes = 0
        tx_bytes = 0
        rx_packets = 0
        tx_packets = 0
        if conn_pb.HasField('stats'):
            latency_ms = conn_pb.stats.latency_us / 1000.0
            rx_bytes = conn_pb.stats.rx_bytes
            tx_bytes = conn_pb.stats.tx_bytes
            rx_packets = conn_pb.stats.rx_packets
            tx_packets = conn_pb.stats.tx_packets

        return PeerConnection(
            conn_id=conn_pb.conn_id,
            tunnel_type=tunnel_type,
            latency_ms=latency_ms,
            rx_bytes=rx_bytes,
            tx_bytes=tx_bytes,
            rx_packets=rx_packets,
            tx_packets=tx_packets,
            loss_rate=conn_pb.loss_rate,
            is_client=conn_pb.is_client,
            network_name=conn_pb.network_name,
            features=list(conn_pb.features) if conn_pb.features else []
        )


@dataclass
class Peer:
    """
    对等体信息

    表示一个对等体节点及其所有连接。
    """
    peer_id: int
    connections: List[PeerConnection]
    default_conn_id: str = ""
    directly_connected_conns: List[str] = None

    def __post_init__(self):
        if self.directly_connected_conns is None:
            self.directly_connected_conns = []

    @staticmethod
    def from_pb(peer_pb: 'PeerInfo') -> 'Peer':
        """
        从 Protobuf 消息创建

        Args:
            peer_pb: Protobuf PeerInfo 消息

        Returns:
            Peer 实例
        """
        connections = [PeerConnection.from_pb(conn) for conn in peer_pb.conns]

        default_conn_id = ""
        if peer_pb.HasField('default_conn_id'):
            # UUID 类型需要转换
            default_conn_id = str(peer_pb.default_conn_id)

        directly_connected = []
        for conn in peer_pb.directly_connected_conns:
            directly_connected.append(str(conn))

        return Peer(
            peer_id=peer_pb.peer_id,
            connections=connections,
            default_conn_id=default_conn_id,
            directly_connected_conns=directly_connected
        )

    @property
    def latency_ms(self) -> float:
        """获取最低延迟"""
        if not self.connections:
            return 0.0
        return min(conn.latency_ms for conn in self.connections)


@dataclass
class Route:
    """
    路由信息

    表示到目标节点的路由。
    """
    peer_id: int
    hostname: str
    ipv4_addr: str
    ipv6_addr: str = ""
    next_hop_peer_id: int = 0
    cost: int = 0
    path_latency: int = 0
    proxy_cidrs: List[str] = None
    version: str = ""
    inst_id: str = ""

    def __post_init__(self):
        if self.proxy_cidrs is None:
            self.proxy_cidrs = []

    @staticmethod
    def from_pb(route_pb: 'PbRoute') -> 'Route':
        """
        从 Protobuf 消息创建

        Args:
            route_pb: Protobuf Route 消息

        Returns:
            Route 实例
        """
        # 安全处理 IPv4 地址
        ipv4_addr = "0.0.0.0"
        if route_pb.HasField('ipv4_addr') and route_pb.ipv4_addr.HasField('address'):
            ip_int = route_pb.ipv4_addr.address.addr
            ipv4_addr = f"{(ip_int >> 24) & 0xFF}.{(ip_int >> 16) & 0xFF}.{(ip_int >> 8) & 0xFF}.{ip_int & 0xFF}"

        # 处理 IPv6 地址
        ipv6_addr = ""
        if route_pb.HasField('ipv6_addr'):
            ipv6_addr = str(route_pb.ipv6_addr)

        return Route(
            peer_id=route_pb.peer_id,
            hostname=route_pb.hostname or "",
            ipv4_addr=ipv4_addr,
            ipv6_addr=ipv6_addr,
            next_hop_peer_id=route_pb.next_hop_peer_id,
            cost=route_pb.cost,
            path_latency=route_pb.path_latency,
            proxy_cidrs=list(route_pb.proxy_cidrs) if route_pb.proxy_cidrs else [],
            version=route_pb.version or "",
            inst_id=route_pb.inst_id or ""
        )


@dataclass
class NodeInfo:
    """
    节点信息

    表示当前节点的基本信息。
    """
    peer_id: int
    hostname: str
    ipv4_addr: str
    version: str
    proxy_cidrs: List[str] = None
    listeners: List[str] = None
    config: str = ""
    inst_id: str = ""

    def __post_init__(self):
        if self.proxy_cidrs is None:
            self.proxy_cidrs = []
        if self.listeners is None:
            self.listeners = []

    @staticmethod
    def from_pb(node_pb: 'PbNodeInfo') -> 'NodeInfo':
        """
        从 Protobuf 消息创建

        Args:
            node_pb: Protobuf NodeInfo 消息

        Returns:
            NodeInfo 实例
        """
        return NodeInfo(
            peer_id=node_pb.peer_id,
            hostname=node_pb.hostname or "",
            ipv4_addr=node_pb.ipv4_addr or "",
            version=node_pb.version or "",
            proxy_cidrs=list(node_pb.proxy_cidrs) if node_pb.proxy_cidrs else [],
            listeners=list(node_pb.listeners) if node_pb.listeners else [],
            config=node_pb.config or "",
            inst_id=node_pb.inst_id or ""
        )