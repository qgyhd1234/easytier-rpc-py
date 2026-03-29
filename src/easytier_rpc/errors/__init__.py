"""
错误处理模块

提供自定义异常类和错误处理器。
"""

from easytier_rpc.errors.exceptions import (
    EasyTierError,
    ConnectionError,
    ConnectionClosedError,
    ConnectionTimeoutError,
    RpcError,
    RpcTimeoutError,
    RpcInvalidMethodError,
    RpcInvalidServiceError,
    RpcExecuteError,
    RpcDecodeError,
    RpcEncodeError,
    RpcMalformatPacketError,
    ProtocolError,
    HeaderDecodeError,
    PacketMergeError,
    CompressionError,
    ConfigurationError,
)
from easytier_rpc.errors.handler import ErrorHandler

__all__ = [
    # 基类
    "EasyTierError",
    # 连接错误
    "ConnectionError",
    "ConnectionClosedError",
    "ConnectionTimeoutError",
    # RPC 错误
    "RpcError",
    "RpcTimeoutError",
    "RpcInvalidMethodError",
    "RpcInvalidServiceError",
    "RpcExecuteError",
    "RpcDecodeError",
    "RpcEncodeError",
    "RpcMalformatPacketError",
    # 协议错误
    "ProtocolError",
    "HeaderDecodeError",
    "PacketMergeError",
    "CompressionError",
    # 配置错误
    "ConfigurationError",
    # 错误处理器
    "ErrorHandler",
]