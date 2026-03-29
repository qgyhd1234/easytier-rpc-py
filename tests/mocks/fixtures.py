"""
pytest fixtures

提供测试用的 fixtures。
"""

import pytest
import struct

from easytier_rpc.protocol.headers import TCPTunnelHeader, PeerManagerHeader
from easytier_rpc.protocol.packet import ZCPacket
from easytier_rpc.protocol.types import PacketType
from easytier_rpc.proto import RpcPacket, RpcResponse, RpcRequest


@pytest.fixture
def sample_tunnel_header():
    """示例 TCP 隧道头部"""
    return TCPTunnelHeader(length=100)


@pytest.fixture
def sample_peer_manager_header():
    """示例对等体管理头部"""
    return PeerManagerHeader(
        from_peer_id=1,
        to_peer_id=2,
        packet_type=PacketType.RpcReq,
        flags=0,
        forward_counter=1,
        reserved=0,
        length=50
    )


@pytest.fixture
def sample_rpc_packet():
    """示例 RPC 数据包"""
    packet = RpcPacket()
    packet.from_peer = 1
    packet.to_peer = 2
    packet.transaction_id = 1
    packet.descriptor.service_name = "TestService"
    packet.descriptor.method_index = 1
    packet.body = b"test_data"
    packet.is_request = True
    packet.total_pieces = 1
    packet.piece_idx = 0
    return packet


@pytest.fixture
def sample_zc_packet(sample_tunnel_header, sample_peer_manager_header, sample_rpc_packet):
    """示例 ZC 数据包"""
    return ZCPacket(
        tunnel_header=sample_tunnel_header,
        peer_manager_header=sample_peer_manager_header,
        rpc_packet=sample_rpc_packet
    )


def create_rpc_response_packet(
    transaction_id: int,
    response_data: bytes = b"",
    error=None
) -> bytes:
    """
    创建 RPC 响应数据包
    
    Args:
        transaction_id: 事务 ID
        response_data: 响应数据
        error: 错误对象
        
    Returns:
        完整的数据包字节
    """
    # 构建 RpcResponse
    rpc_response = RpcResponse()
    rpc_response.response = response_data
    if error:
        rpc_response.error.CopyFrom(error)
    
    # 构建 RpcPacket
    rpc_packet = RpcPacket()
    rpc_packet.from_peer = 2
    rpc_packet.to_peer = 1
    rpc_packet.transaction_id = transaction_id
    rpc_packet.body = rpc_response.SerializeToString()
    rpc_packet.is_request = False
    rpc_packet.total_pieces = 1
    rpc_packet.piece_idx = 0
    rpc_packet.compression_info.algo = 1  # NoneAlgo
    
    # 构建头部
    rpc_packet_data = rpc_packet.SerializeToString()
    
    peer_manager_header = PeerManagerHeader(
        from_peer_id=2,
        to_peer_id=1,
        packet_type=PacketType.RpcResp,
        flags=0,
        forward_counter=1,
        reserved=0,
        length=len(rpc_packet_data)
    )
    
    tunnel_header = TCPTunnelHeader(length=16 + len(rpc_packet_data))
    
    return tunnel_header.encode() + peer_manager_header.encode() + rpc_packet_data


@pytest.fixture
def create_response_packet():
    """创建响应数据包的 fixture"""
    return create_rpc_response_packet