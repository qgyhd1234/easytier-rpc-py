"""
服务模块基类

定义所有 RPC 服务模块的公共接口和共享逻辑。
"""

from abc import ABC, abstractmethod
from typing import Any, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from easytier_rpc.client import RpcClientBase


class ServiceBase(ABC):
    """
    服务基类（同步）

    所有同步服务模块继承此基类，提供共享的请求构建和 RPC 调用逻辑。
    """

    # 子类必须定义服务常量
    SERVICE_NAME: str = ""

    def __init__(
        self,
        instance_name: str,
        rpc_client: "RpcClientBase",
        peer_id: int = 1,
        timeout_ms: Optional[int] = None
    ):
        """
        初始化服务

        Args:
            instance_name: EasyTier 实例名称
            rpc_client: RPC 客户端实例
            peer_id: 目标节点 ID（默认 1，表示本节点）
            timeout_ms: RPC 调用超时时间（毫秒）
        """
        self._instance_name = instance_name
        self._rpc_client = rpc_client
        self._peer_id = peer_id
        self._timeout_ms = timeout_ms

    def _build_request(self, request: Any) -> None:
        """
        构建请求，设置 instance_selector

        Args:
            request: Protobuf 请求消息实例
        """
        # 设置实例选择器
        if hasattr(request, 'instance'):
            request.instance.instance_selector.name = self._instance_name

    def _call_rpc(self, method_index: int, data: bytes) -> bytes:
        """
        执行同步 RPC 调用

        Args:
            method_index: 方法索引
            data: 序列化的请求数据

        Returns:
            序列化的响应数据
        """
        return self._rpc_client.call(
            peer_id=self._peer_id,
            service_name=self.SERVICE_NAME,
            method_index=method_index,
            data=data,
            timeout_ms=self._timeout_ms
        )


class AsyncServiceBase(ABC):
    """
    服务基类（异步）

    所有异步服务模块继承此基类，提供共享的请求构建和异步 RPC 调用逻辑。
    """

    # 子类必须定义服务常量
    SERVICE_NAME: str = ""

    def __init__(
        self,
        instance_name: str,
        rpc_client: "RpcClientBase",
        peer_id: int = 1,
        timeout_ms: Optional[int] = None
    ):
        """
        初始化服务

        Args:
            instance_name: EasyTier 实例名称
            rpc_client: 异步 RPC 客户端实例
            peer_id: 目标节点 ID（默认 1，表示本节点）
            timeout_ms: RPC 调用超时时间（毫秒）
        """
        self._instance_name = instance_name
        self._rpc_client = rpc_client
        self._peer_id = peer_id
        self._timeout_ms = timeout_ms

    def _build_request(self, request: Any) -> None:
        """
        构建请求，设置 instance_selector

        Args:
            request: Protobuf 请求消息实例
        """
        # 设置实例选择器
        if hasattr(request, 'instance'):
            request.instance.instance_selector.name = self._instance_name

    async def _call_rpc(self, method_index: int, data: bytes) -> bytes:
        """
        执行异步 RPC 调用

        Args:
            method_index: 方法索引
            data: 序列化的请求数据

        Returns:
            序列化的响应数据
        """
        return await self._rpc_client.call(
            peer_id=self._peer_id,
            service_name=self.SERVICE_NAME,
            method_index=method_index,
            data=data,
            timeout_ms=self._timeout_ms
        )


class ManageServiceBase(ServiceBase):
    """
    管理级服务基类（同步）

    用于 WebClientService 等不需要 instance_name 的管理服务。
    """

    def _build_request(self, request: Any) -> None:
        """管理级服务不需要设置 instance_selector"""
        pass


class AsyncManageServiceBase(AsyncServiceBase):
    """
    管理级服务基类（异步）

    用于 WebClientService 等不需要 instance_name 的管理服务。
    """

    def _build_request(self, request: Any) -> None:
        """管理级服务不需要设置 instance_selector"""
        pass