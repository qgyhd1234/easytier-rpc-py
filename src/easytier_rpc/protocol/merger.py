"""
分片合并器

处理 RPC 响应数据包的分片合并。
"""

import time
from typing import Dict, List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from easytier_rpc.proto import common_pb2


class PacketMerger:
    """
    数据包分片合并器
    
    管理 RPC 响应分片的合并，按 transaction_id 分组存储数据包，
    当所有分片到达后合并为完整的数据包。
    """
    
    def __init__(self, timeout_seconds: float = 30.0):
        """
        初始化合并器
        
        Args:
            timeout_seconds: 分片超时时间（秒），超过此时间未完成合并的分片将被清理
        """
        self._packet_groups: Dict[int, List['common_pb2.RpcPacket']] = {}
        self._timeout_seconds = timeout_seconds
        self._last_updated = time.time()
    
    def feed(self, packet: 'common_pb2.RpcPacket') -> Optional['common_pb2.RpcPacket']:
        """
        输入一个数据包分片
        
        如果所有分片都已到达，返回合并后的完整数据包；
        否则返回 None，等待更多分片。
        
        Args:
            packet: RpcPacket 分片
            
        Returns:
            合并后的完整 RpcPacket，或 None（如果分片不完整）
        """
        transaction_id = packet.transaction_id
        
        # 创建或更新分组
        if transaction_id not in self._packet_groups:
            self._packet_groups[transaction_id] = []
        
        self._packet_groups[transaction_id].append(packet)
        self._last_updated = time.time()
        
        # 尝试合并当前分组
        return self._try_merge_group(transaction_id)
    
    def _try_merge_group(self, transaction_id: int) -> Optional['common_pb2.RpcPacket']:
        """
        尝试合并指定事务的分片
        
        Args:
            transaction_id: 事务 ID
            
        Returns:
            合并后的 RpcPacket，或 None
        """
        from easytier_rpc.proto import common_pb2
        
        packets = self._packet_groups.get(transaction_id, [])
        if not packets:
            return None
        
        first_packet = packets[0]
        total_pieces = first_packet.total_pieces
        
        # 无需分片的情况
        if total_pieces <= 1:
            # 清理分组并返回第一个数据包
            del self._packet_groups[transaction_id]
            return first_packet
        
        # 检查是否收集了所有分片
        if len(packets) < total_pieces:
            return None
        
        # 按分片索引排序
        packets.sort(key=lambda p: p.piece_idx)
        
        # 验证分片索引是否连续
        for i, packet in enumerate(packets):
            if packet.piece_idx != i:
                # 分片索引不连续，无法合并
                return None
        
        # 合并 body 字段
        merged_body = b''.join(packet.body for packet in packets)
        
        # 创建合并后的数据包
        merged_packet = common_pb2.RpcPacket()
        merged_packet.CopyFrom(first_packet)
        merged_packet.body = merged_body
        merged_packet.total_pieces = 1
        merged_packet.piece_idx = 0
        
        # 清理分组
        del self._packet_groups[transaction_id]
        
        return merged_packet
    
    def cleanup_old_packets(self) -> None:
        """
        清理超时未完成合并的数据包
        
        清理超过 timeout_seconds 未完成合并的分片分组。
        """
        current_time = time.time()
        expired_transactions = []
        
        for transaction_id in self._packet_groups:
            # 使用最后更新时间作为判断依据
            if current_time - self._last_updated > self._timeout_seconds:
                expired_transactions.append(transaction_id)
        
        # 删除超时的事务
        for transaction_id in expired_transactions:
            del self._packet_groups[transaction_id]
    
    def last_updated_time(self) -> float:
        """
        获取最后更新时间
        
        Returns:
            最后更新时间戳
        """
        return self._last_updated
    
    def get_pending_count(self) -> int:
        """
        获取等待合并的事务数量
        
        Returns:
            待处理事务数量
        """
        return len(self._packet_groups)
    
    def clear(self) -> None:
        """
        清空所有待处理的分片
        """
        self._packet_groups.clear()