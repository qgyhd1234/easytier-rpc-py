"""
日志配置

提供统一的日志配置和获取接口。
"""

import logging
import sys
from typing import Optional


def setup_logger(
    level: int = logging.INFO,
    format_str: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    stream: Optional[object] = None
) -> None:
    """
    配置全局日志
    
    Args:
        level: 日志级别 (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        format_str: 日志格式字符串
        stream: 输出流，默认为 sys.stderr
    """
    if stream is None:
        stream = sys.stderr
    
    logging.basicConfig(
        level=level,
        format=format_str,
        stream=stream
    )


def get_logger(name: str) -> logging.Logger:
    """
    获取指定名称的日志器
    
    Args:
        name: 日志器名称，通常使用模块名
        
    Returns:
        logging.Logger 实例
    """
    return logging.getLogger(name)


class LoggerMixin:
    """
    日志混入类
    
    为类提供日志功能，子类可通过 self.logger 访问日志器。
    """
    
    @property
    def logger(self) -> logging.Logger:
        """
        获取类对应的日志器
        
        Returns:
            logging.Logger 实例
        """
        if not hasattr(self, '_logger'):
            self._logger = get_logger(self.__class__.__module__ + '.' + self.__class__.__name__)
        return self._logger