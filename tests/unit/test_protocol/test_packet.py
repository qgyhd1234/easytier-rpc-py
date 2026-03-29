"""
数据包测试
"""

import pytest

from easytier_rpc.protocol.packet import ZCPacket
from easytier_rpc.protocol.headers import TCPTunnelHeader, PeerManagerHeader
from easytier_rpc.protocol.types import PacketType
from easytier_rpc.proto import RpcPacket


class TestZCPacket:
    """ZC 数据包测试"""
    
    def test_encode(self, sample_rpc_packet):
        """测试编码"""
        tunnel_header = TCPTunnelHeader(length=0)
        peer_manager_header = PeerManagerHeader(
            from_peer_id=1,
            to_peer_id=2,
            packet_type=PacketType.RpcReq,
            flags=0,
            forward_counter=1,
            reserved=0,
            length=0
        )
        
        zc_packet = ZCPacket(
            tunnel_header=tunnel_header,
            peer_manager_header=peer_manager_header,
            rpc_packet=sample_rpc_packet
        )
        
        encoded = zc_packet.encode()
        
        # 验证长度
        assert len(encoded) == 4 + 16 + len(sample_rpc_packet.SerializeToString())
        
        # 验证头部长度字段已更新
        assert zc_packet.tunnel_header.length == 16 + len(sample_rpc_packet.SerializeToString())
        assert zc_packet.peer_manager_header.length == len(sample_rpc_packet.SerializeToString())
    
    def test_decode(self, sample_rpc_packet):
        """测试解码"""
        # 先编码
        tunnel_header = TCPTunnelHeader(length=0)
        peer_manager_header = PeerManagerHeader(
            from_peer_id=1,
            to_peer_id=2,
            packet_type=PacketType.RpcReq,
            flags=0,
            forward_counter=1,
            reserved=0,
            length=0
        )
        
        original = ZCPacket(
            tunnel_header=tunnel_header,
            peer_manager_header=peer_manager_header,
            rpc_packet=sample_rpc_packet
        )
        
        encoded = original.encode()
        
        # 再解码
        decoded = ZCPacket.decode(encoded)
        
        # 验证内容
        assert decoded.tunnel_header.length == original.tunnel_header.length
        assert decoded.peer_manager_header.from_peer_id == original.peer_manager_header.from_peer_id
        assert decoded.peer_manager_header.to_peer_id == original.peer_manager_header.to_peer_id
        assert decoded.rpc_packet.transaction_id == original.rpc_packet.transaction_id
        assert decoded.rpc_packet.body == original.rpc_packet.body
    
    def test_encode_decode_roundtrip(self):
        """测试编解码往返"""
        # 创建完整的 RpcPacket
        rpc_packet = RpcPacket()
        rpc_packet.from_peer = 1
        rpc_packet.to_peer = 2
        rpc_packet.transaction_id = 12345
        rpc_packet.descriptor.service_name = "TestService"
        rpc_packet.descriptor.method_index = 5
        rpc_packet.body = b"test_payload_data"
        rpc_packet.is_request = True
        rpc_packet.total_pieces = 1
        rpc_packet.piece_idx = 0
        
        tunnel_header = TCPTunnelHeader(length=0)
        peer_manager_header = PeerManagerHeader(
            from_peer_id=1,
            to_peer_id=2,
            packet_type=PacketType.RpcReq,
            flags=0,
            forward_counter=1,
            reserved=0,
            length=0
        )
        
        original = ZCPacket(
            tunnel_header=tunnel_header,
            peer_manager_header=peer_manager_header,
            rpc_packet=rpc_packet
        )
        
        encoded = original.encode()
        decoded = ZCPacket.decode(encoded)
        
        assert decoded.rpc_packet.transaction_id == 12345
        assert decoded.rpc_packet.descriptor.service_name == "TestService"
        assert decoded.rpc_packet.body == b"test_payload_data"
    
    def test_validate(self, sample_rpc_packet):
        """测试验证"""
        tunnel_header = TCPTunnelHeader(length=0)
        peer_manager_header = PeerManagerHeader(
            from_peer_id=1,
            to_peer_id=2,
            packet_type=PacketType.RpcReq,
            flags=0,
            forward_counter=1,
            reserved=0,
            length=0
        )
        
        zc_packet = ZCPacket(
            tunnel_header=tunnel_header,
            peer_manager_header=peer_manager_header,
            rpc_packet=sample_rpc_packet
        )
        
        # 编码后长度字段会被更新，应该验证通过
        zc_packet.encode()
        assert zc_packet.validate() is True