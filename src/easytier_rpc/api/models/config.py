"""
配置数据模型

定义配置管理相关的数据模型。
"""

from dataclasses import dataclass
from enum import Enum
from typing import List, Optional


class ConfigPatchAction(Enum):
    """配置修补操作枚举"""
    ADD = 0
    REMOVE = 1
    CLEAR = 2


@dataclass
class PortForwardPatch:
    """
    端口转发修补

    表示端口转发配置的修补操作。
    """
    action: ConfigPatchAction
    src_addr: str
    dst_addr: str


@dataclass
class StringPatch:
    """
    字符串修补

    表示字符串值的修补操作。
    """
    action: ConfigPatchAction
    value: str


@dataclass
class UrlPatch:
    """
    URL 修补

    表示 URL 的修补操作。
    """
    action: ConfigPatchAction
    url: str


@dataclass
class InstanceConfigPatch:
    """
    实例配置修补

    表示网络实例配置的完整修补请求。
    """
    hostname: Optional[str] = None
    port_forwards: List[PortForwardPatch] = None
    connectors: List[UrlPatch] = None
    mapped_listeners: List[UrlPatch] = None

    def __post_init__(self):
        if self.port_forwards is None:
            self.port_forwards = []
        if self.connectors is None:
            self.connectors = []
        if self.mapped_listeners is None:
            self.mapped_listeners = []