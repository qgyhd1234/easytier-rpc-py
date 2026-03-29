"""
协议头部测试
"""

import pytest
import struct

from easytier_rpc.protocol.headers import TCPTunnelHeader, PeerManagerHeader


class TestTCPTunnelHeader:
    """TCP 隧道头部测试"""
    
    def test_encode(self):
        """测试编码"""
        header = TCPTunnelHeader(length=100)
        encoded = header.encode()
        
        assert len(encoded) == 4
        assert struct.unpack('<I', encoded)[0] == 100
    
    def test_decode(self):
        """测试解码"""
        data = struct.pack('<I', 200)
        header = TCPTunnelHeader.decode(data)
        
        assert header.length == 200
    
    def test_encode_decode_roundtrip(self):
        """测试编解码往返"""
        original = TCPTunnelHeader(length=12345)
        encoded = original.encode()
        decoded = TCPTunnelHeader.decode(encoded)
        
        assert decoded.length == original.length
    
    def test_decode_short_data_raises(self):
        """测试解码短数据抛出异常"""
        with pytest.raises(ValueError):
            TCPTunnelHeader.decode(b'\x00\x00')


class TestPeerManagerHeader:
    """对等体管理头部测试"""
    
    def test_encode(self):
        """测试编码"""
        header = PeerManagerHeader(
            from_peer_id=1,
            to_peer_id=2,
            packet_type=8,
            flags=0,
            forward_counter=1,
            reserved=0,
            length=50
        )
        encoded = header.encode()
        
        assert len(encoded) == 16
        
        values = struct.unpack('<IIBBBBI', encoded)
        assert values == (1, 2, 8, 0, 1, 0, 50)
    
    def test_decode(self):
        """测试解码"""
        data = struct.pack('<IIBBBBI', 10, 20, 9, 1, 2, 3, 100)
        header = PeerManagerHeader.decode(data)
        
        assert header.from_peer_id == 10
        assert header.to_peer_id == 20
        assert header.packet_type == 9
        assert header.flags == 1
        assert header.forward_counter == 2
        assert header.reserved == 3
        assert header.length == 100
    
    def test_encode_decode_roundtrip(self):
        """测试编解码往返"""
        original = PeerManagerHeader(
            from_peer_id=123,
            to_peer_id=456,
            packet_type=8,
            flags=1,
            forward_counter=5,
            reserved=2,
            length=789
        )
        encoded = original.encode()
        decoded = PeerManagerHeader.decode(encoded)
        
        assert decoded.from_peer_id == original.from_peer_id
        assert decoded.to_peer_id == original.to_peer_id
        assert decoded.packet_type == original.packet_type
        assert decoded.flags == original.flags
        assert decoded.forward_counter == original.forward_counter
        assert decoded.reserved == original.reserved
        assert decoded.length == original.length
    
    def test_decode_short_data_raises(self):
        """测试解码短数据抛出异常"""
        with pytest.raises(ValueError):
            PeerManagerHeader.decode(b'\x00' * 8)