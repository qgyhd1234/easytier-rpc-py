"""
协议头部定义

TCP 隧道头部和对等体管理头部。
"""

import struct
from dataclasses import dataclass


@dataclass
class TCPTunnelHeader:
    """
    TCP 隧道头部 (4 字节)
    
    包含后续数据总长度（不含自身 4 字节）。
    """
    length: int
    
    def encode(self) -> bytes:
        """编码为小端字节序"""
        return struct.pack('<I', self.length)
    
    @staticmethod
    def decode(data: bytes) -> 'TCPTunnelHeader':
        """从字节解码"""
        if len(data) < 4:
            raise ValueError("TCPTunnelHeader 需要至少 4 字节")
        length = struct.unpack('<I', data[:4])[0]
        return TCPTunnelHeader(length=length)
    
    def __len__(self) -> int:
        """返回头部大小"""
        return 4


@dataclass
class PeerManagerHeader:
    """
    对等体管理头部 (16 字节)
    
    用于路由和数据包分类。
    """
    from_peer_id: int    # U32 发送方节点 ID
    to_peer_id: int      # U32 接收方节点 ID
    packet_type: int     # U8 数据包类型
    flags: int           # U8 标志位
    forward_counter: int # U8 转发计数器
    reserved: int        # U8 保留字段
    length: int          # U32 RpcPacket 长度
    
    def encode(self) -> bytes:
        """编码为小端字节序"""
        return struct.pack(
            '<IIBBBBI',
            self.from_peer_id,
            self.to_peer_id,
            self.packet_type,
            self.flags,
            self.forward_counter,
            self.reserved,
            self.length
        )
    
    @staticmethod
    def decode(data: bytes) -> 'PeerManagerHeader':
        """从字节解码"""
        if len(data) < 16:
            raise ValueError("PeerManagerHeader 需要至少 16 字节")
        values = struct.unpack('<IIBBBBI', data[:16])
        return PeerManagerHeader(*values)
    
    def __len__(self) -> int:
        """返回头部大小"""
        return 16