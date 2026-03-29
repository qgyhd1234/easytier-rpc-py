"""
数据包封装

ZCPacket 类实现数据包的编解码。
"""

from dataclasses import dataclass
from typing import TYPE_CHECKING

from easytier_rpc.protocol.headers import TCPTunnelHeader, PeerManagerHeader

if TYPE_CHECKING:
    from easytier_rpc.proto import common_pb2


@dataclass
class ZCPacket:
    """
    ZC 数据包封装
    
    组合 TCPTunnelHeader + PeerManagerHeader + RpcPacket。
    
    数据包结构:
    ┌──────────────────┬──────────────────────┬──────────────────┐
    │ TCPTunnelHeader  │ PeerManagerHeader    │ RpcPacket (PB)   │
    │    (4 bytes)     │    (16 bytes)        │     (变长)       │
    └──────────────────┴──────────────────────┴──────────────────┘
    """
    tunnel_header: TCPTunnelHeader
    peer_manager_header: PeerManagerHeader
    rpc_packet: 'common_pb2.RpcPacket'
    
    def encode(self) -> bytes:
        """
        编码为字节序列
        
        自动计算并设置各头部的长度字段。
        """
        from easytier_rpc.proto import common_pb2
        
        rpc_packet_data = self.rpc_packet.SerializeToString()
        
        # 设置 PeerManagerHeader 的长度字段
        self.peer_manager_header.length = len(rpc_packet_data)
        
        # 设置 TCPTunnelHeader 的长度字段
        # 包含 PeerManagerHeader (16) + RpcPacket
        self.tunnel_header.length = 16 + len(rpc_packet_data)
        
        return (
            self.tunnel_header.encode() +
            self.peer_manager_header.encode() +
            rpc_packet_data
        )
    
    @staticmethod
    def decode(data: bytes) -> 'ZCPacket':
        """
        从字节序列解码
        
        Args:
            data: 完整的数据包字节（包含所有头部和 RpcPacket）
            
        Returns:
            ZCPacket 实例
        """
        from easytier_rpc.proto import common_pb2
        
        # 解码 TCPTunnelHeader (前 4 字节)
        tunnel_header = TCPTunnelHeader.decode(data[:4])
        
        # 解码 PeerManagerHeader (字节 4-20)
        peer_manager_header = PeerManagerHeader.decode(data[4:20])
        
        # 解码 RpcPacket (字节 20 开始)
        rpc_packet_data = data[20:20 + peer_manager_header.length]
        
        rpc_packet = common_pb2.RpcPacket()
        rpc_packet.ParseFromString(rpc_packet_data)
        
        return ZCPacket(
            tunnel_header=tunnel_header,
            peer_manager_header=peer_manager_header,
            rpc_packet=rpc_packet
        )
    
    def validate(self) -> bool:
        """
        验证数据包完整性
        
        Returns:
            True 如果数据包有效
        """
        # 检查长度一致性
        expected_length = 16 + len(self.rpc_packet.SerializeToString())
        if self.tunnel_header.length != expected_length:
            return False
        
        if self.peer_manager_header.length != len(self.rpc_packet.SerializeToString()):
            return False
        
        return True