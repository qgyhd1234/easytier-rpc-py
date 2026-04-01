"""
统计数据模型

定义统计信息和 Prometheus 指标的数据模型。
"""

from dataclasses import dataclass
from typing import Dict, List, TYPE_CHECKING

if TYPE_CHECKING:
    from easytier_rpc.proto.api_instance_pb2 import MetricSnapshot as PbMetricSnapshot


@dataclass
class MetricSnapshot:
    """
    指标快照

    表示单个指标的名称、值和标签。
    """
    name: str
    value: int
    labels: Dict[str, str]

    @staticmethod
    def from_pb(metric_pb: 'PbMetricSnapshot') -> 'MetricSnapshot':
        """
        从 Protobuf 消息创建

        Args:
            metric_pb: Protobuf MetricSnapshot 消息

        Returns:
            MetricSnapshot 实例
        """
        return MetricSnapshot(
            name=metric_pb.name,
            value=metric_pb.value,
            labels=dict(metric_pb.labels) if metric_pb.labels else {}
        )


@dataclass
class StatsInfo:
    """
    统计信息

    包含多个指标快照。
    """
    metrics: List[MetricSnapshot]

    @staticmethod
    def from_pb_list(metrics_pb: List['PbMetricSnapshot']) -> 'StatsInfo':
        """
        从 Protobuf 消息列表创建

        Args:
            metrics_pb: Protobuf MetricSnapshot 消息列表

        Returns:
            StatsInfo 实例
        """
        return StatsInfo(
            metrics=[MetricSnapshot.from_pb(m) for m in metrics_pb]
        )


@dataclass
class PrometheusStats:
    """
    Prometheus 格式统计信息

    包含 Prometheus 文本格式的统计数据。
    """
    text: str