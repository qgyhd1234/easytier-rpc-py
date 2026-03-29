"""
同步客户端使用示例

演示如何使用 SyncEasyTierClient 进行 RPC 调用。
"""

import sys
import os

# 添加 src 目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from easytier_rpc.api.sync import SyncEasyTierClient


def main():
    # 配置连接参数
    instance_name='my-network'
    host = "127.0.0.1"
    port = 15999
    
    # 使用上下文管理器自动管理连接
    with SyncEasyTierClient(
        instance_name=instance_name,
        host=host,
        port=port
    ) as client:
        print("=" * 50)
        print("EasyTier RPC 同步客户端示例")
        print("=" * 50)
        
        # 获取节点信息
        try:
            node = client.get_node_info()
            print(f"\n节点信息:")
            print(f"  Peer ID: {node.peer_id}")
            print(f"  主机名: {node.hostname}")
            print(f"  IP 地址: {node.ipv4_addr}")
            print(f"  版本: {node.version}")
        except Exception as e:
            print(f"获取节点信息失败: {e}")
            return
        
        # 列出对等体
        try:
            peers = client.list_peers()
            print(f"\n对等体列表 ({len(peers)} 个):")
            for peer in peers:
                print(f"  Peer ID: {peer.peer_id}")
                for conn in peer.connections:
                    print(f"    - 连接: {conn.conn_id}")
                    print(f"      类型: {conn.tunnel_type}")
                    print(f"      延迟: {conn.latency_ms:.2f} ms")
                    print(f"      RX/TX: {conn.rx_bytes}/{conn.tx_bytes} bytes")
        except Exception as e:
            print(f"获取对等体列表失败: {e}")
        
        # 列出路由
        try:
            routes = client.list_routes()
            print(f"\n路由表 ({len(routes)} 条):")
            for route in routes:
                print(f"  {route.hostname} -> {route.ipv4_addr}")
                print(f"    下一跳: {route.next_hop_peer_id}, 代价: {route.cost}")
        except Exception as e:
            print(f"获取路由表失败: {e}")
        
        print("\n" + "=" * 50)


if __name__ == "__main__":
    main()