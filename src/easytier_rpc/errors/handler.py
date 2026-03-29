"""
错误处理器

处理 Protobuf 错误响应并转换为自定义异常。
"""

import logging
from typing import TYPE_CHECKING

from easytier_rpc.errors.exceptions import (
    RpcError,
    RpcTimeoutError,
    RpcInvalidMethodError,
    RpcInvalidServiceError,
    RpcExecuteError,
    RpcDecodeError,
    RpcEncodeError,
    RpcMalformatPacketError,
)

if TYPE_CHECKING:
    from easytier_rpc.proto import error_pb2


logger = logging.getLogger(__name__)


class ErrorHandler:
    """
    RPC 错误处理器
    
    将 Protobuf Error 消息转换为对应的自定义异常。
    """
    
    # 错误类型映射
    ERROR_HANDLERS = {
        'other_error': lambda error: RpcError(error.other_error.error_message, "other_error"),
        'invalid_method_index': lambda error: RpcInvalidMethodError(
            error.invalid_method_index.service_name,
            error.invalid_method_index.method_index
        ),
        'invalid_service': lambda error: RpcInvalidServiceError(
            error.invalid_service.service_name
        ),
        'prost_decode_error': lambda error: RpcDecodeError(),
        'prost_encode_error': lambda error: RpcEncodeError(),
        'execute_error': lambda error: RpcExecuteError(error.execute_error.error_message),
        'malformat_rpc_packet': lambda error: RpcMalformatPacketError(
            error.malformat_rpc_packet.error_message
        ),
        'timeout': lambda error: RpcTimeoutError(error.timeout.error_message),
    }
    
    @staticmethod
    def parse_rpc_error(error_pb: 'error_pb2.Error') -> RpcError:
        """
        解析 Protobuf 错误消息
        
        Args:
            error_pb: Protobuf Error 消息
            
        Returns:
            对应的 RpcError 子类实例
        """
        # 获取设置的错误类型字段
        error_kind = error_pb.WhichOneof('error_kind')
        
        if error_kind is None:
            return RpcError("未知错误", "unknown")
        
        # 使用映射表创建对应的异常
        if error_kind in ErrorHandler.ERROR_HANDLERS:
            try:
                return ErrorHandler.ERROR_HANDLERS[error_kind](error_pb)
            except Exception as e:
                logger.error(f"解析错误消息失败: {e}")
                return RpcError(f"解析错误失败: {error_kind}", error_kind)
        
        # 未知的错误类型
        logger.warning(f"未知的错误类型: {error_kind}")
        return RpcError(f"未知错误类型: {error_kind}", error_kind)
    
    @staticmethod
    def has_error(error_pb: 'error_pb2.Error') -> bool:
        """
        检查是否有错误
        
        Args:
            error_pb: Protobuf Error 消息
            
        Returns:
            True 如果存在错误
        """
        return error_pb.WhichOneof('error_kind') is not None
    
    @staticmethod
    def get_error_message(error_pb: 'error_pb2.Error') -> str:
        """
        获取错误消息
        
        Args:
            error_pb: Protobuf Error 消息
            
        Returns:
            错误消息字符串
        """
        error_kind = error_pb.WhichOneof('error_kind')
        
        if error_kind is None:
            return "无错误"
        
        # 获取具体错误对象的详细信息
        error_obj = getattr(error_pb, error_kind)
        
        # 尝试获取 error_message 属性
        if hasattr(error_obj, 'error_message'):
            return error_obj.error_message
        
        # 对于其他错误类型，返回基本信息
        if error_kind == 'invalid_method_index':
            return f"服务: {error_obj.service_name}, 方法索引: {error_obj.method_index}"
        elif error_kind == 'invalid_service':
            return f"服务: {error_obj.service_name}"
        
        return f"错误类型: {error_kind}"