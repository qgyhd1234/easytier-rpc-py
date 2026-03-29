"""
高级 API 基类

定义 EasyTier 客户端的高级接口。
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, TYPE_CHECKING

from easytier_rpc.api.models import Peer, Route, NodeInfo

if TYPE_CHECKING:
    from easytier_rpc.client import RpcClientBase


class EasyTierClientBase(ABC):
    """
    EasyTier 客户端抽象基类
    
    定义高级业务接口，如列出对等体、路由等。
    """
    
    # RPC 服务名称
    SERVICE_PEER_MANAGE = "PeerManageRpc"
    SERVICE_CONNECTOR_MANAGE = "ConnectorManageRpc"
    
    # 方法索引
    METHOD_LIST_PEER = 1
    METHOD_LIST_ROUTE = 2
    METHOD_DUMP_ROUTE = 3
    METHOD_LIST_FOREIGN_NETWORK = 4
    METHOD_LIST_GLOBAL_FOREIGN_NETWORK = 5
    METHOD_SHOW_NODE_INFO = 6
    METHOD_LIST_CONNECTOR = 1  # ConnectorManageRpc
    
    def __init__(self, instance_name: str):
        """
        初始化客户端
        
        Args:
            instance_name: EasyTier 实例名称
        """
        self._instance_name = instance_name
    
    @property
    def instance_name(self) -> str:
        """实例名称"""
        return self._instance_name
    
    @abstractmethod
    def list_peers(self) -> List[Peer]:
        """
        列出所有对等体
        
        Returns:
            Peer 列表
        """
        pass
    
    @abstractmethod
    def list_routes(self) -> List[Route]:
        """
        列出路由表
        
        Returns:
            Route 列表
        """
        pass
    
    @abstractmethod
    def get_node_info(self) -> NodeInfo:
        """
        获取当前节点信息
        
        Returns:
            NodeInfo 实例
        """
        pass
    
    @abstractmethod
    def dump_route(self) -> Dict[str, Any]:
        """
        导出路由详情
        
        Returns:
            路由详情字典
        """
        pass
    
    @abstractmethod
    def list_foreign_network(self) -> Dict[str, Any]:
        """
        列出外部网络
        
        Returns:
            外部网络信息
        """
        pass
    
    def _build_instance_selector(self, request) -> None:
        """
        构建实例选择器
        
        Args:
            request: Protobuf 请求消息
        """
        request.instance.instance_selector.name = self._instance_name