# EasyTier RPC 客户端项目

## 项目概述

本项目是 EasyTier P2P 网络的 RPC 客户端库，用于与 EasyTier 节点进行通信。

**版本**: 0.2.0

**特性**:
- 支持同步 (`SyncEasyTierClient`) 和异步 (`AsyncEasyTierClient`) 两种接口
- 完整的压缩 (Zstd) 和分片支持
- 模块化设计，易于扩展
- 完善的错误处理和类型提示

## 项目结构

```
rpc-client/
├── src/easytier_rpc/        # 核心源码
│   ├── api/                 # 高级 API
│   │   ├── sync.py          # 同步客户端
│   │   ├── async_impl.py    # 异步客户端
│   │   ├── models.py        # 数据模型
│   │   └── base.py          # 基类定义
│   ├── client/              # RPC 客户端核心
│   │   ├── sync.py          # 同步 RPC 实现
│   │   ├── async_impl.py    # 异步 RPC 实现
│   │   └── base.py          # 客户端基类
│   ├── protocol/            # 协议层
│   │   ├── headers.py       # TCP/PeerManager 头部
│   │   ├── packet.py        # 数据包处理
│   │   ├── merger.py        # 分片合并器
│   │   └── compression.py   # 压缩处理
│   ├── transport/           # 传输层
│   │   ├── sync_impl.py     # 同步传输
│   │   └── async_impl.py    # 异步传输
│   ├── errors/              # 错误处理
│   ├── proto/               # Protobuf 模块
│   └── utils/               # 工具函数
├── examples/                # 使用示例
│   ├── sync_example.py      # 同步示例
│   └── async_example.py     # 异步示例
├── tests/                   # 测试
│   ├── unit/                # 单元测试
│   ├── integration/         # 集成测试
│   ├── e2e/                 # 端到端测试
│   └ mocks/                 # Mock 对象
├── docs/                    # 文档
│   ├── Introduction.md      # 简介
│   ├── method-tables.md     # 方法表
│   └── python-example.md    # Python 示例
├── proto/                   # 原始 Protobuf 文件
├── pyproject.toml           # 项目配置
└── README.md                # 项目说明
```

## 核心模块

### API 层 (`src/easytier_rpc/api/`)

| 类 | 说明 |
|------|------|
| `SyncEasyTierClient` | 同步高级客户端，使用 `with` 语句管理连接 |
| `AsyncEasyTierClient` | 异步高级客户端，使用 `async with` 语句管理连接 |
| `EasyTierClientBase` | 客户端抽象基类，定义业务接口 |
| `Peer` | 对等体信息 (peer_id, connections) |
| `PeerConnection` | 连接信息 (conn_id, tunnel_type, latency_ms, rx/tx_bytes, loss_rate) |
| `Route` | 路由信息 (peer_id, hostname, ipv4_addr, next_hop_peer_id, cost, path_latency) |
| `NodeInfo` | 节点信息 (peer_id, hostname, ipv4_addr, version) |
| `Connector` | 连接器信息 (conn_id, peer_id, status) |

**API 方法**:
- `list_peers()`: 列出所有对等体
- `list_routes()`: 列出路由表
- `get_node_info()`: 获取节点信息
- `dump_route()`: 导出路由详情
- `list_foreign_network()`: 列出外部网络
- `list_connectors()`: 列出连接器 (仅异步)

### Client 层 (`src/easytier_rpc/client/`)

| 类 | 说明 |
|------|------|
| `RpcClientBase` | RPC 客户端基类，管理事务 ID、请求追踪 |
| `SyncRpcClient` | 同步 RPC 客户端 |
| `AsyncRpcClient` | 异步 RPC 客户端，支持并发请求 |

**核心方法**:
- `call(peer_id, proto_name, service_name, method_index, data, timeout_ms)`: RPC 调用

### Protocol 层 (`src/easytier_rpc/protocol/`)

| 类 | 说明 |
|------|------|
| `TCPTunnelHeader` | TCP 隧道头部 (4 字节)，length 字段 |
| `PeerManagerHeader` | 对等体管理头部 (16 字节)，from/to_peer_id, packet_type, flags, length |
| `PacketMerger` | 分片数据包合并器 |
| `CompressionHandler` | Zstd 压缩处理 |
| `PacketType` | 数据包类型枚举 (RpcReq=8, RpcResp=9) |

### Transport 层 (`src/easytier_rpc/transport/`)

| 类 | 说明 |
|------|------|
| `TransportBase` | 传输层基类 |
| `SyncTcpTransport` | 同步 TCP 传输 |
| `AsyncTcpTransport` | 异步 TCP 传输 |

### Errors (`src/easytier_rpc/errors/`)

| 异常类 | 说明 |
|------|------|
| `EasyTierError` | 基础异常类 |
| `ConnectionError` | 连接错误 |
| `RpcError` | RPC 调用错误 |
| `TimeoutError` | 超时错误 |
| `CompressionError` | 压缩错误 |

## 使用示例

### 同步客户端

```python
from easytier_rpc import SyncEasyTierClient

with SyncEasyTierClient(
    instance_name='my-network',
    host='127.0.0.1',
    port=15999
) as client:
    # 获取节点信息
    node = client.get_node_info()
    print(f"节点: {node.hostname} ({node.ipv4_addr})")
    
    # 列出对等体
    peers = client.list_peers()
    for peer in peers:
        print(f"Peer {peer.peer_id}: 延迟 {peer.latency_ms:.2f}ms")
    
    # 列出路由
    routes = client.list_routes()
    for route in routes:
        print(f"{route.hostname} -> {route.ipv4_addr}")
```

### 异步客户端

```python
import asyncio
from easytier_rpc import AsyncEasyTierClient

async def main():
    async with AsyncEasyTierClient(
        instance_name='my-network',
        host='127.0.0.1',
        port=15999
    ) as client:
        # 并发获取多个信息
        node, peers, routes = await asyncio.gather(
            client.get_node_info(),
            client.list_peers(),
            client.list_routes()
        )
        
        print(f"节点: {node.hostname}")
        print(f"对等体: {len(peers)} 个")
        print(f"路由: {len(routes)} 条")

asyncio.run(main())
```

## 协议说明

### 数据包结构

```
┌──────────────────┬──────────────────────┬──────────────────┐
│ TCPTunnelHeader  │ PeerManagerHeader    │ RpcPacket (PB)   │
│    (4 bytes)     │    (16 bytes)        │     (变长)       │
└──────────────────┴──────────────────────┴──────────────────┘
```

**头部字段**:

| 字段 | 类型 | 说明 |
|------|------|------|
| tunnel.length | U32 LE | 后续数据长度 |
| from_peer_id | U32 LE | 发送方节点 ID |
| to_peer_id | U32 LE | 接收方节点 ID |
| packet_type | U8 | 8=RPC_REQ, 9=RPC_RESP |
| flags | U8 | 标志位 |
| forward_counter | U8 | 转发计数 |
| reserved | U8 | 保留 |
| pm.length | U32 LE | RpcPacket 长度 |

### RPC 调用流程

```
┌─────────────┐                    ┌─────────────┐
│   Client    │                    │   Server    │
└──────┬──────┘                    └──────┬──────┘
       │                                  │
       │  1. RpcRequest + RpcPacket        │
       │  2. 添加 Headers                  │
       │─────────────────────────────────>│
       │                                  │  3. 解析请求
       │                                  │  4. 执行方法
       │  6. 解析 RpcResponse              │  5. 构建响应
       │<─────────────────────────────────│
       │                                  │
```

### 压缩与分片

- **压缩**: 支持 Zstd 算法，通过 `compression_info.algo` 协商
- **分片**: 大数据包通过 `total_pieces` 和 `piece_idx` 分片传输，`PacketMerger` 合并

### 服务方法索引

**PeerManageRpc**:

| 索引 | 方法 | 说明 |
|------|------|------|
| 1 | ListPeer | 列出对等体 |
| 2 | ListRoute | 列出路由 |
| 3 | DumpRoute | 导出路由 |
| 4 | ListForeignNetwork | 外部网络 |
| 5 | ListGlobalForeignNetwork | 全局外部网络 |
| 6 | ShowNodeInfo | 节点信息 |

**ConnectorManageRpc**:

| 索引 | 方法 | 说明 |
|------|------|------|
| 1 | ListConnector | 列出连接器 |

## 配置与运行

### 安装

```bash
# 使用 uv (推荐)
uv sync

# 安装测试依赖
uv sync --extra test

# 使用 pip
pip install easytier-rpc-client
```

### 运行示例

```bash
# 同步示例
python examples/sync_example.py

# 异步示例
python examples/async_example.py
```

### 测试

```bash
# 运行所有测试
uv run pytest

# 单元测试
uv run pytest tests/unit/

# 带覆盖率
uv run pytest --cov=src/easytier_rpc
```

## 注意事项

1. `instance_name` 必须与目标 EasyTier 节点配置一致
2. 默认 RPC 端口 15999
3. 同步客户端阻塞调用，适合简单场景；异步客户端支持并发
4. 使用上下文管理器确保连接正确关闭

## 依赖

**核心依赖**:
- Python >= 3.10
- protobuf >= 5.0.0
- zstandard >= 0.15.0

**测试依赖**:
- pytest >= 7.0.0
- pytest-asyncio >= 0.21.0
- pytest-mock >= 3.10.0
- pytest-cov >= 4.0.0