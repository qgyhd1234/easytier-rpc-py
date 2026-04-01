"""
LoggerRpc 服务模块

提供日志配置管理的 RPC 方法。
"""

from easytier_rpc.api.services._base import ServiceBase, AsyncServiceBase
from easytier_rpc.api.models.logger import LogLevel

from easytier_rpc.proto.api_logger_pb2 import (
    SetLoggerConfigRequest,
    SetLoggerConfigResponse,
    GetLoggerConfigRequest,
    GetLoggerConfigResponse,
)


class LoggerServiceSync(ServiceBase):
    """
    LoggerRpc 同步服务

    提供日志配置管理的方法。
    """

    SERVICE_NAME = "LoggerRpc"

    # 方法索引常量
    METHOD_SET_LOGGER_CONFIG = 1
    METHOD_GET_LOGGER_CONFIG = 2

    def set_logger_config(self, level: LogLevel) -> None:
        """
        设置日志级别

        Args:
            level: 日志级别
        """
        request = SetLoggerConfigRequest()
        request.level = level.value

        response_data = self._call_rpc(
            self.METHOD_SET_LOGGER_CONFIG,
            request.SerializeToString()
        )

        response = SetLoggerConfigResponse()
        response.ParseFromString(response_data)

    def get_logger_config(self) -> LogLevel:
        """
        获取当前日志级别

        Returns:
            LogLevel 实例
        """
        request = GetLoggerConfigRequest()

        response_data = self._call_rpc(
            self.METHOD_GET_LOGGER_CONFIG,
            request.SerializeToString()
        )

        response = GetLoggerConfigResponse()
        response.ParseFromString(response_data)

        return LogLevel.from_pb(response.level)


class LoggerServiceAsync(AsyncServiceBase):
    """
    LoggerRpc 异步服务

    提供日志配置管理的异步方法。
    """

    SERVICE_NAME = "LoggerRpc"

    # 方法索引常量
    METHOD_SET_LOGGER_CONFIG = 1
    METHOD_GET_LOGGER_CONFIG = 2

    async def set_logger_config(self, level: LogLevel) -> None:
        """异步设置日志级别"""
        request = SetLoggerConfigRequest()
        request.level = level.value

        response_data = await self._call_rpc(
            self.METHOD_SET_LOGGER_CONFIG,
            request.SerializeToString()
        )

        response = SetLoggerConfigResponse()
        response.ParseFromString(response_data)

    async def get_logger_config(self) -> LogLevel:
        """异步获取当前日志级别"""
        request = GetLoggerConfigRequest()

        response_data = await self._call_rpc(
            self.METHOD_GET_LOGGER_CONFIG,
            request.SerializeToString()
        )

        response = GetLoggerConfigResponse()
        response.ParseFromString(response_data)

        return LogLevel.from_pb(response.level)