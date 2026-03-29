"""
Protobuf 消息定义模块

包含 EasyTier RPC 所需的所有 Protobuf 消息类型。

生成命令:
cd EasyTier/easytier/src/proto
protoc --python_out=. *.proto
然后将生成的 *_pb2.py 文件复制到此目录
"""

from easytier_rpc.proto.common_pb2 import (
    RpcPacket,
    RpcRequest,
    RpcResponse,
    RpcDescriptor,
    RpcCompressionInfo,
    CompressionAlgoPb,
    UUID,
    Ipv4Addr,
    Ipv6Addr,
    IpAddr,
)
from easytier_rpc.proto.error_pb2 import Error
from easytier_rpc.proto.api_instance_pb2 import (
    ListPeerRequest,
    ListPeerResponse,
    ListRouteRequest,
    ListRouteResponse,
    ShowNodeInfoRequest,
    ShowNodeInfoResponse,
    InstanceIdentifier,
    PeerInfo,
    PeerConnInfo,
    Route,
    NodeInfo,
)

# InstanceSelector is a nested class inside InstanceIdentifier
InstanceSelector = InstanceIdentifier.InstanceSelector

__all__ = [
    # Common
    "RpcPacket",
    "RpcRequest",
    "RpcResponse",
    "RpcDescriptor",
    "RpcCompressionInfo",
    "CompressionAlgoPb",
    "UUID",
    "Ipv4Addr",
    "Ipv6Addr",
    "IpAddr",
    # Error
    "Error",
    # API Instance
    "ListPeerRequest",
    "ListPeerResponse",
    "ListRouteRequest",
    "ListRouteResponse",
    "ShowNodeInfoRequest",
    "ShowNodeInfoResponse",
    "InstanceIdentifier",
    "InstanceSelector",
    "PeerInfo",
    "PeerConnInfo",
    "Route",
    "NodeInfo",
]