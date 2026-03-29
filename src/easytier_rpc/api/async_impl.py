"""
异步高级 API

提供异步的 EasyTier 客户端实现。
"""

import logging
from typing import List, Dict, Any

from easytier_rpc.api.base import EasyTierClientBase
from easytier_rpc.api.models import Peer, Route, NodeInfo
from easytier_rpc.client.async_impl import AsyncRpcClient
from easytier_rpc.proto import (
    ListPeerRequest,
    ListPeerResponse,
    ListRouteRequest,
    ListRouteResponse,
    ShowNodeInfoRequest,
    ShowNodeInfoResponse,
)

logger = logging.getLogger(__name__)


class AsyncEasyTierClient(EasyTierClientBase):
    """
    异步 EasyTier 客户端
    
    提供非阻塞的高级 API 调用。
    """
    
    def __init__(
        self,
        instance_name: str,
        host: str = "127.0.0.1",
        port: int = 15999,
        timeout_ms: int = 5000,
        compression_enabled: bool = False
    ):
        """
        初始化异步客户端
        
        Args:
            instance_name: EasyTier 实例名称
            host: RPC 服务地址
            port: RPC 服务端口
            timeout_ms: 默认超时时间（毫秒）
            compression_enabled: 是否启用压缩
        """
        super().__init__(instance_name)
        self._host = host
        self._port = port
        self._client = AsyncRpcClient(
            timeout_ms=timeout_ms,
            compression_enabled=compression_enabled
        )
    
    async def connect(self) -> None:
        """异步建立连接"""
        await self._client.connect((self._host, self._port))
    
    async def close(self) -> None:
        """异步关闭连接"""
        await self._client.close()
    
    async def list_peers(self) -> List[Peer]:
        """
        异步列出所有对等体
        
        Returns:
            Peer 列表
        """
        request = ListPeerRequest()
        self._build_instance_selector(request)
        
        response_data = await self._client.call(
            peer_id=1,
            service_name=self.SERVICE_PEER_MANAGE,
            method_index=self.METHOD_LIST_PEER,
            data=request.SerializeToString()
        )
        
        response = ListPeerResponse()
        response.ParseFromString(response_data)
        
        return [Peer.from_pb(peer_info) for peer_info in response.peer_infos]
    
    async def list_routes(self) -> List[Route]:
        """
        异步列出路由表
        
        Returns:
            Route 列表
        """
        request = ListRouteRequest()
        self._build_instance_selector(request)
        
        response_data = await self._client.call(
            peer_id=1,
            service_name=self.SERVICE_PEER_MANAGE,
            method_index=self.METHOD_LIST_ROUTE,
            data=request.SerializeToString()
        )
        
        response = ListRouteResponse()
        response.ParseFromString(response_data)
        
        return [Route.from_pb(route) for route in response.routes]
    
    async def get_node_info(self) -> NodeInfo:
        """
        异步获取当前节点信息
        
        Returns:
            NodeInfo 实例
        """
        request = ShowNodeInfoRequest()
        self._build_instance_selector(request)
        
        response_data = await self._client.call(
            peer_id=1,
            service_name=self.SERVICE_PEER_MANAGE,
            method_index=self.METHOD_SHOW_NODE_INFO,
            data=request.SerializeToString()
        )
        
        response = ShowNodeInfoResponse()
        response.ParseFromString(response_data)
        
        return NodeInfo.from_pb(response.node_info)
    
    async def dump_route(self) -> Dict[str, Any]:
        """
        异步导出路由详情
        
        Returns:
            路由详情字典
        """
        # TODO: 实现 DumpRoute RPC
        raise NotImplementedError("DumpRoute 尚未实现")
    
    async def list_foreign_network(self) -> Dict[str, Any]:
        """
        异步列出外部网络
        
        Returns:
            外部网络信息
        """
        # TODO: 实现 ListForeignNetwork RPC
        raise NotImplementedError("ListForeignNetwork 尚未实现")
    
    async def __aenter__(self) -> 'AsyncEasyTierClient':
        """进入异步上下文，自动连接"""
        await self.connect()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb) -> bool:
        """退出异步上下文，自动关闭"""
        await self.close()
        return False