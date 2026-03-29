"""
数据模型

定义业务层数据模型，提供从 Protobuf 消息转换的功能。
"""

from dataclasses import dataclass
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from easytier_rpc.proto import PeerInfo, Route as PbRoute, NodeInfo as PbNodeInfo, PeerConnInfo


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
    loss_rate: float
    
    @staticmethod
    def from_pb(conn_pb: 'PeerConnInfo') -> 'PeerConnection':
        """
        从 Protobuf 消息创建
        
        Args:
            conn_pb: Protobuf PeerConnInfo 消息
            
        Returns:
            PeerConnection 实例
        """
        return PeerConnection(
            conn_id=conn_pb.conn_id,
            tunnel_type=conn_pb.tunnel.tunnel_type if conn_pb.HasField('tunnel') else "unknown",
            latency_ms=conn_pb.stats.latency_us / 1000.0 if conn_pb.HasField('stats') else 0.0,
            rx_bytes=conn_pb.stats.rx_bytes if conn_pb.HasField('stats') else 0,
            tx_bytes=conn_pb.stats.tx_bytes if conn_pb.HasField('stats') else 0,
            loss_rate=conn_pb.loss_rate
        )


@dataclass
class Peer:
    """
    对等体信息
    
    表示一个对等体节点及其所有连接。
    """
    peer_id: int
    connections: List[PeerConnection]
    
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
        return Peer(
            peer_id=peer_pb.peer_id,
            connections=connections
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
    next_hop_peer_id: int
    cost: int
    path_latency: int
    
    @staticmethod
    def from_pb(route_pb: 'PbRoute') -> 'Route':
        """
        从 Protobuf 消息创建
        
        Args:
            route_pb: Protobuf Route 消息
            
        Returns:
            Route 实例
        """
        # 安全处理 IP 地址
        ipv4_addr = "0.0.0.0"
        
        if route_pb.HasField('ipv4_addr') and route_pb.ipv4_addr.HasField('address'):
            ip_int = route_pb.ipv4_addr.address.addr
            ipv4_addr = f"{(ip_int >> 24) & 0xFF}.{(ip_int >> 16) & 0xFF}.{(ip_int >> 8) & 0xFF}.{ip_int & 0xFF}"
        
        return Route(
            peer_id=route_pb.peer_id,
            hostname=route_pb.hostname or "",
            ipv4_addr=ipv4_addr,
            next_hop_peer_id=route_pb.next_hop_peer_id,
            cost=route_pb.cost,
            path_latency=route_pb.path_latency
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
            hostname=node_pb.hostname,
            ipv4_addr=node_pb.ipv4_addr,
            version=node_pb.version
        )


@dataclass
class Connector:
    """
    连接器信息
    """
    conn_id: str
    peer_id: int
    status: str
    
    @staticmethod
    def from_pb(conn_pb) -> 'Connector':
        """从 Protobuf 消息创建"""
        return Connector(
            conn_id=conn_pb.conn_id,
            peer_id=conn_pb.peer_id,
            status=conn_pb.status
        )