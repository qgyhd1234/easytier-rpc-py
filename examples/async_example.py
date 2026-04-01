"""
异步客户端使用示例

演示如何使用 AsyncEasyTierClient 进行 RPC 调用。
"""

import asyncio
import sys
import os

# 添加 src 目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from easytier_rpc.api.async_impl import AsyncEasyTierClient


async def main():
    # 配置连接参数
    instance_name='my-network'
    host = "127.0.0.1"
    port = 15999
    
    # 使用异步上下文管理器自动管理连接
    async with AsyncEasyTierClient(
        instance_name=instance_name,
        host=host,
        port=port
    ) as client:
        print("=" * 50)
        print("EasyTier RPC 异步客户端示例")
        print("=" * 50)
        
        # 并发获取多个信息
        try:
            # 并发执行多个 RPC 调用
            node_task = asyncio.create_task(client.peer.get_node_info())
            peers_task = asyncio.create_task(client.peer.list_peers())
            routes_task = asyncio.create_task(client.peer.list_routes())

            # 等待所有任务完成
            node = await node_task
            peers = await peers_task
            routes = await routes_task
            
            # 显示节点信息
            print(f"\n节点信息:")
            print(f"  Peer ID: {node.peer_id}")
            print(f"  主机名: {node.hostname}")
            print(f"  IP 地址: {node.ipv4_addr}")
            print(f"  版本: {node.version}")
            
            # 显示对等体
            print(f"\n对等体列表 ({len(peers)} 个):")
            for peer in peers:
                print(f"  Peer ID: {peer.peer_id}")
                for conn in peer.connections:
                    print(f"    - 类型: {conn.tunnel_type}, 延迟: {conn.latency_ms:.2f} ms")
            
            # 显示路由
            print(f"\n路由表 ({len(routes)} 条):")
            for route in routes:
                print(f"  {route.hostname} -> {route.ipv4_addr} (cost: {route.cost})")
                
        except Exception as e:
            print(f"RPC 调用失败: {e}")
        
        print("\n" + "=" * 50)


if __name__ == "__main__":
    asyncio.run(main())