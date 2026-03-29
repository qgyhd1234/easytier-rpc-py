"""
自定义异常类

定义 EasyTier RPC 客户端的异常层次结构。
"""


class EasyTierError(Exception):
    """
    EasyTier 错误基类
    
    所有 EasyTier 相关异常的基类。
    """
    
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


# ============================================================================
# 连接错误
# ============================================================================

class ConnectionError(EasyTierError):
    """
    连接错误基类
    
    与网络连接相关的错误。
    """
    pass


class ConnectionClosedError(ConnectionError):
    """
    连接已关闭错误
    
    当尝试在已关闭的连接上执行操作时抛出。
    """
    pass


class ConnectionTimeoutError(ConnectionError):
    """
    连接超时错误
    
    当连接或接收操作超时时抛出。
    """
    
    def __init__(self, message: str, timeout: float = None):
        self.timeout = timeout
        super().__init__(message)


# ============================================================================
# RPC 错误
# ============================================================================

class RpcError(EasyTierError):
    """
    RPC 错误基类
    
    RPC 调用相关的错误。
    """
    
    def __init__(self, message: str, error_kind: str = None):
        self.error_kind = error_kind
        super().__init__(message)


class RpcTimeoutError(RpcError):
    """
    RPC 调用超时错误
    """
    
    def __init__(self, message: str, timeout_ms: int = None):
        self.timeout_ms = timeout_ms
        super().__init__(message, error_kind="timeout")


class RpcInvalidMethodError(RpcError):
    """
    无效方法索引错误
    
    当 RPC 方法索引不存在时抛出。
    """
    
    def __init__(self, service_name: str, method_index: int):
        self.service_name = service_name
        self.method_index = method_index
        message = f"无效方法索引: service={service_name}, method_index={method_index}"
        super().__init__(message, error_kind="invalid_method_index")


class RpcInvalidServiceError(RpcError):
    """
    无效服务错误
    
    当 RPC 服务不存在时抛出。
    """
    
    def __init__(self, service_name: str):
        self.service_name = service_name
        message = f"无效服务: service={service_name}"
        super().__init__(message, error_kind="invalid_service")


class RpcExecuteError(RpcError):
    """
    RPC 执行错误
    
    当 RPC 方法执行过程中出错时抛出。
    """
    
    def __init__(self, message: str):
        super().__init__(message, error_kind="execute_error")


class RpcDecodeError(RpcError):
    """
    RPC 解码错误
    
    当 Protobuf 解码失败时抛出。
    """
    
    def __init__(self, message: str = "Protobuf 解码失败"):
        super().__init__(message, error_kind="prost_decode_error")


class RpcEncodeError(RpcError):
    """
    RPC 编码错误
    
    当 Protobuf 编码失败时抛出。
    """
    
    def __init__(self, message: str = "Protobuf 编码失败"):
        super().__init__(message, error_kind="prost_encode_error")


class RpcMalformatPacketError(RpcError):
    """
    RPC 数据包格式错误
    
    当 RPC 数据包格式不正确时抛出。
    """
    
    def __init__(self, message: str):
        super().__init__(message, error_kind="malformat_rpc_packet")


# ============================================================================
# 协议错误
# ============================================================================

class ProtocolError(EasyTierError):
    """
    协议错误基类
    
    协议处理相关的错误。
    """
    pass


class HeaderDecodeError(ProtocolError):
    """
    头部解码错误
    
    当数据包头部解码失败时抛出。
    """
    
    def __init__(self, message: str = "头部解码失败"):
        super().__init__(message)


class PacketMergeError(ProtocolError):
    """
    数据包合并错误
    
    当分片数据包合并失败时抛出。
    """
    
    def __init__(self, message: str, transaction_id: int = None):
        self.transaction_id = transaction_id
        super().__init__(message)


class CompressionError(ProtocolError):
    """
    压缩错误
    
    当压缩或解压缩操作失败时抛出。
    """
    
    def __init__(self, message: str, algo: str = None):
        self.algo = algo
        super().__init__(message)


# ============================================================================
# 配置错误
# ============================================================================

class ConfigurationError(EasyTierError):
    """
    配置错误
    
    当配置参数无效时抛出。
    """
    pass