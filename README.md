# EasyTier RPC 客户端

EasyTier P2P 网络的 RPC 客户端库，支持同步和异步接口。

## 特性

- 支持同步 (`SyncEasyTierClient`) 和异步 (`AsyncEasyTierClient`) 接口
- 完整的 Zstd 压缩支持
- 分片数据包合并
- 清晰的分层架构设计
- 完整的类型注解

## 安装

```bash
# 使用 uv
uv sync

# 或使用 pip
pip install -e .
```

## 快速开始

### 同步客户端

```python
from easytier_rpc.api.sync import SyncEasyTierClient

with SyncEasyTierClient(
    instance_name='my-network',
    host='127.0.0.1',
    port=15999
) as client:
    # 获取节点信息
    node = client.get_node_info()
    print(f"节点 ID: {node.peer_id}")
    
    # 列出对等体
    peers = client.list_peers()
    for peer in peers:
        print(f"Peer ID: {peer.peer_id}")
    
    # 列出路由
    routes = client.list_routes()
    for route in routes:
        print(f"{route.hostname} -> {route.ipv4_addr}")
```

### 异步客户端

```python
import asyncio
from easytier_rpc.api.async_impl import AsyncEasyTierClient

async def main():
    async with AsyncEasyTierClient(
        instance_name='my-network',
        host='127.0.0.1',
        port=15999
    ) as client:
        # 并发获取多个信息
        node = await client.get_node_info()
        peers = await client.list_peers()
        routes = await client.list_routes()

asyncio.run(main())
```

## 架构

```
┌─────────────────────────────────────────────────────────────┐
│                    API Layer (api/)                          │
│  SyncEasyTierClient / AsyncEasyTierClient                   │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                 Client Layer (client/)                       │
│  SyncRpcClient / AsyncRpcClient                             │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                Transport Layer (transport/)                  │
│  SyncTcpTunnel / AsyncTcpTunnel                             │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                 Protocol Layer (protocol/)                   │
│  Headers, ZCPacket, PacketMerger, CompressionHandler        │
└─────────────────────────────────────────────────────────────┘
```

## 开发

### 运行测试

```bash
uv run pytest tests/ -v
```

### 类型检查

```bash
uv run pyright src/easytier_rpc/
```

## 许可证

MIT License