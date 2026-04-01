# EasyTier RPC 客户端项目

## 项目概述

本项目是 EasyTier P2P 网络的 RPC 客户端库，用于与 EasyTier 节点进行通信。

**版本**: 0.2.0

**特性**:
- 支持同步 (`SyncEasyTierClient`) 和异步 (`AsyncEasyTierClient`) 两种接口
- 完整的压缩 (Zstd) 和分片支持
- 模块化服务设计，易于扩展
- 完善的错误处理和类型提示
- 支持 14 个 RPC 服务，35+ 方法

## 项目结构

```
rpc-client/
├── src/easytier_rpc/        # 核心源码
│   ├── api/                 # 高级 API
│   │   ├── sync.py          # 同步客户端
│   │   ├── async_impl.py    # 异步客户端
│   │   ├── base.py          # 基类定义
│   │   ├── services/        # 服务模块
│   │   │   ├── _base.py     # 服务基类
│   │   │   ├── peer_manage.py      # PeerManageRpc
│   │   │   ├── connector_manage.py # ConnectorManageRpc
│   │   │   ├── stats.py            # StatsRpc
│   │   │   ├── mapped_listener.py  # MappedListenerManageRpc
│   │   │   ├── vpn_portal.py       # VpnPortalRpc
│   │   │   ├── tcp_proxy.py        # TcpProxyRpc
│   │   │   ├── acl_manage.py       # AclManageRpc
│   │   │   ├── port_forward.py     # PortForwardManageRpc
│   │   │   ├── credential_manage.py # CredentialManageRpc
│   │   │   ├── web_client.py       # WebClientService
│   │   │   ├── config_rpc.py       # ConfigRpc
│   │   │   ├── magic_dns.py        # MagicDnsServerRpc
│   │   │   └── logger_rpc.py       # LoggerRpc
│   │   └── models/         # 数据模型
│   │       ├── common.py    # Peer, Route, NodeInfo
│   │       ├── connector.py # Connector
│   │       ├── stats.py     # MetricSnapshot
│   │       └── ...          # 其他模型
│   ├── client/              # RPC 客户端核心
│   │   ├── sync.py          # 同步 RPC 实现
│   │   ├── async_impl.py    # 异步 RPC 实现
│   │   └── base.py          # 客户端基类
│   ├── protocol/            # 协议层
│   ├── transport/           # 传输层
│   ├── errors/              # 错误处理
│   ├── proto/               # Protobuf 模块
│   └── utils/               # 工具函数
├── examples/                # 使用示例
├── tests/                   # 测试
├── docs/                    # 文档
└── pyproject.toml           # 项目配置
```

## 核心模块

### API 层 (`src/easytier_rpc/api/`)

#### 客户端

| 类 | 说明 |
|------|------|
| `SyncEasyTierClient` | 同步高级客户端，使用 `with` 语句管理连接 |
| `AsyncEasyTierClient` | 异步高级客户端，使用 `async with` 语句管理连接 |

#### 服务模块访问

客户端通过服务属性访问各服务模块：

```python
# 服务属性列表
client.peer           # PeerManageRpc (对等体/路由管理)
client.connector      # ConnectorManageRpc (连接器管理)
client.stats          # StatsRpc (统计信息)
client.mapped_listener # MappedListenerManageRpc (映射监听器)
client.vpn_portal     # VpnPortalRpc (VPN 门户)
client.tcp_proxy      # TcpProxyRpc (TCP 代理)
client.acl            # AclManageRpc (ACL 管理)
client.port_forward   # PortForwardManageRpc (端口转发)
client.credential     # CredentialManageRpc (凭证管理)
client.web            # WebClientService (网络实例管理)
client.config         # ConfigRpc (配置管理)
client.dns            # MagicDnsServerRpc (DNS 服务)
client.logger_service # LoggerRpc (日志配置)
```

#### 数据模型

| 类 | 说明 |
|------|------|
| `Peer` | 对等体信息 (peer_id, connections) |
| `PeerConnection` | 连接信息 (conn_id, tunnel_type, latency_ms, rx/tx_bytes, loss_rate) |
| `Route` | 路由信息 (peer_id, hostname, ipv4_addr, next_hop_peer_id, cost, path_latency) |
| `NodeInfo` | 节点信息 (peer_id, hostname, ipv4_addr, version) |
| `Connector` | 连接器信息 (url, status) |
| `MetricSnapshot` | 指标快照 (name, value, labels) |
| `VpnPortalInfo` | VPN 门户信息 |
| `TcpProxyEntry` | TCP 代理条目 |
| `AclStats` | ACL 统计信息 |
| `Whitelist` | 白名单信息 |
| `CredentialInfo` | 凭证信息 |
| `GeneratedCredential` | 生成的凭证 |
| `NetworkMeta` | 网络实例元数据 |
| `NetworkInstanceRunningInfo` | 网络实例运行信息 |
| `LogLevel` | 日志级别枚举 |

### 服务方法

#### PeerManageRpc (client.peer)

| 索引 | 方法 | 说明 |
|------|------|------|
| 1 | `list_peers()` | 列出对等体 |
| 2 | `list_routes()` | 列出路由 |
| 3 | `dump_route()` | 导出路由详情 |
| 4 | `list_foreign_network()` | 列出外部网络 |
| 5 | `list_global_foreign_network()` | 列出全局外部网络 |
| 6 | `get_node_info()` | 获取节点信息 |
| 7 | `get_foreign_network_summary()` | 获取外部网络摘要 |

#### ConnectorManageRpc (client.connector)

| 索引 | 方法 | 说明 |
|------|------|------|
| 1 | `list_connectors()` | 列出连接器 |

#### StatsRpc (client.stats)

| 索引 | 方法 | 说明 |
|------|------|------|
| 1 | `get_stats()` | 获取统计信息 |
| 2 | `get_prometheus_stats()` | 获取 Prometheus 格式统计 |

#### CredentialManageRpc (client.credential)

| 索引 | 方法 | 说明 |
|------|------|------|
| 1 | `generate_credential()` | 生成凭证 |
| 2 | `revoke_credential()` | 撤销凭证 |
| 3 | `list_credentials()` | 列出凭证 |

#### 其他服务

| 服务 | 方法 |
|------|------|
| MappedListenerManageRpc | `list_mapped_listeners()` |
| VpnPortalRpc | `get_vpn_portal_info()` |
| TcpProxyRpc | `list_tcp_proxy_entries()` |
| AclManageRpc | `get_acl_stats()`, `get_whitelist()` |
| PortForwardManageRpc | `list_port_forwards()` |

### Client 层 (`src/easytier_rpc/client/`)

| 类 | 说明 |
|------|------|
| `RpcClientBase` | RPC 客户端基类，管理事务 ID、请求追踪 |
| `SyncRpcClient` | 同步 RPC 客户端 |
| `AsyncRpcClient` | 异步 RPC 客户端，支持并发请求 |

**核心方法**:
- `call(peer_id, service_name, method_index, data, timeout_ms)`: RPC 调用

## 使用示例

### 同步客户端

```python
from easytier_rpc import SyncEasyTierClient

with SyncEasyTierClient(
    instance_name='my-network',
    host='127.0.0.1',
    port=15999
) as client:
    # 服务模块访问 (推荐)
    peers = client.peer.list_peers()
    routes = client.peer.list_routes()
    node = client.peer.get_node_info()
    stats = client.stats.get_stats()

    # 向后兼容的顶层方法
    peers = client.list_peers()
    routes = client.list_routes()
    node = client.get_node_info()

    # 打印信息
    print(f"节点: {node.hostname} ({node.ipv4_addr})")
    for peer in peers:
        print(f"Peer {peer.peer_id}: 延迟 {peer.latency_ms:.2f}ms")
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
            client.peer.get_node_info(),
            client.peer.list_peers(),
            client.peer.list_routes()
        )

        print(f"节点: {node.hostname}")
        print(f"对等体: {len(peers)} 个")
        print(f"路由: {len(routes)} 条")

asyncio.run(main())
```

### 完整服务访问示例

```python
from easytier_rpc import SyncEasyTierClient

with SyncEasyTierClient('my-network', '127.0.0.1', 15999) as client:
    # PeerManageRpc
    peers = client.peer.list_peers()
    routes = client.peer.list_routes()
    node = client.peer.get_node_info()
    dump = client.peer.dump_route()
    foreign = client.peer.list_foreign_network()

    # StatsRpc
    stats = client.stats.get_stats()
    prom = client.stats.get_prometheus_stats()

    # ConnectorManageRpc
    connectors = client.connector.list_connectors()

    # VpnPortalRpc
    vpn_info = client.vpn_portal.get_vpn_portal_info()

    # AclManageRpc
    acl_stats = client.acl.get_acl_stats()
    whitelist = client.acl.get_whitelist()

    # CredentialManageRpc
    cred = client.credential.generate_credential(ttl_seconds=3600)
    creds = client.credential.list_credentials()
```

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
5. 部分服务 (WebClientService, ConfigRpc, MagicDnsServerRpc, LoggerRpc) 需要额外的 proto 文件支持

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