"""
配置管理

提供 RPC 客户端的配置管理。
"""

from dataclasses import dataclass, field
from typing import Optional, Tuple


@dataclass
class RpcConfig:
    """
    RPC 配置
    
    RPC 调用的基本配置参数。
    """
    default_timeout_ms: int = 5000
    default_peer_id: int = 1
    compression_enabled: bool = False
    compression_algo: str = "zstd"
    
    def get_timeout_seconds(self) -> float:
        """获取超时时间（秒）"""
        return self.default_timeout_ms / 1000.0


@dataclass
class ClientConfig:
    """
    客户端配置
    
    EasyTier 客户端的连接配置。
    """
    host: str = "127.0.0.1"
    port: int = 15999
    instance_name: str = "default"
    connect_timeout: Optional[float] = None
    
    def get_addr(self) -> Tuple[str, int]:
        """获取连接地址"""
        return (self.host, self.port)


@dataclass
class Config:
    """
    全局配置
    
    组合所有配置项。
    """
    rpc: RpcConfig = field(default_factory=RpcConfig)
    client: ClientConfig = field(default_factory=ClientConfig)
    debug: bool = False
    log_level: str = "INFO"
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Config':
        """
        从字典创建配置
        
        Args:
            data: 配置字典
            
        Returns:
            Config 实例
        """
        rpc_data = data.get('rpc', {})
        client_data = data.get('client', {})
        
        return cls(
            rpc=RpcConfig(**rpc_data),
            client=ClientConfig(**client_data),
            debug=data.get('debug', False),
            log_level=data.get('log_level', 'INFO')
        )
    
    @classmethod
    def default(cls) -> 'Config':
        """
        获取默认配置
        
        Returns:
            默认的 Config 实例
        """
        return cls()