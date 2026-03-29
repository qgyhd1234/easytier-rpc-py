"""
协议类型定义

包含枚举类型和类型别名。
"""

import enum
from typing import TypeAlias


class PacketType(enum.IntEnum):
    """数据包类型枚举"""
    Invalid = 0
    Data = 1
    HandShake = 2
    RoutePacket = 3  # deprecated
    Ping = 4
    Pong = 5
    TaRpc = 6  # deprecated
    Route = 7  # deprecated
    RpcReq = 8
    RpcResp = 9
    ForeignNetworkPacket = 10
    KcpSrc = 11
    KcpDst = 12


class CompressionAlgo(enum.IntEnum):
    """压缩算法枚举"""
    NoneAlgo = 1
    Zstd = 2


# 类型别名
PeerId: TypeAlias = int
RpcTransactId: TypeAlias = int