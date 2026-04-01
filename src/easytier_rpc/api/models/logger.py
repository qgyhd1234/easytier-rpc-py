"""
日志数据模型

定义日志配置相关的数据模型。
"""

from enum import IntEnum


class LogLevel(IntEnum):
    """日志级别枚举"""
    DISABLED = 0
    ERROR = 1
    WARNING = 2
    INFO = 3
    DEBUG = 4
    TRACE = 5

    @classmethod
    def from_pb(cls, level: int) -> 'LogLevel':
        """
        从 Protobuf 值创建

        Args:
            level: Protobuf LogLevel 值

        Returns:
            LogLevel 实例
        """
        return cls(level)