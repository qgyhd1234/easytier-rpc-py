"""
StatsRpc 服务模块

提供统计信息获取的 RPC 方法。
"""

from typing import List

from easytier_rpc.api.services._base import ServiceBase, AsyncServiceBase
from easytier_rpc.api.models.stats import MetricSnapshot, StatsInfo, PrometheusStats

from easytier_rpc.proto.api_instance_pb2 import (
    GetStatsRequest,
    GetStatsResponse,
    GetPrometheusStatsRequest,
    GetPrometheusStatsResponse,
)


class StatsServiceSync(ServiceBase):
    """
    StatsRpc 同步服务

    提供统计信息获取的方法。
    """

    SERVICE_NAME = "StatsRpc"

    # 方法索引常量
    METHOD_GET_STATS = 1
    METHOD_GET_PROMETHEUS_STATS = 2

    def get_stats(self) -> StatsInfo:
        """
        获取统计信息

        Returns:
            StatsInfo 实例
        """
        request = GetStatsRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_GET_STATS,
            request.SerializeToString()
        )

        response = GetStatsResponse()
        response.ParseFromString(response_data)

        return StatsInfo.from_pb_list(response.metrics)

    def get_prometheus_stats(self) -> PrometheusStats:
        """
        获取 Prometheus 格式统计信息

        Returns:
            PrometheusStats 实例
        """
        request = GetPrometheusStatsRequest()
        self._build_request(request)

        response_data = self._call_rpc(
            self.METHOD_GET_PROMETHEUS_STATS,
            request.SerializeToString()
        )

        response = GetPrometheusStatsResponse()
        response.ParseFromString(response_data)

        return PrometheusStats(text=response.prometheus_text)


class StatsServiceAsync(AsyncServiceBase):
    """
    StatsRpc 异步服务

    提供统计信息获取的异步方法。
    """

    SERVICE_NAME = "StatsRpc"

    # 方法索引常量
    METHOD_GET_STATS = 1
    METHOD_GET_PROMETHEUS_STATS = 2

    async def get_stats(self) -> StatsInfo:
        """
        异步获取统计信息

        Returns:
            StatsInfo 实例
        """
        request = GetStatsRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_GET_STATS,
            request.SerializeToString()
        )

        response = GetStatsResponse()
        response.ParseFromString(response_data)

        return StatsInfo.from_pb_list(response.metrics)

    async def get_prometheus_stats(self) -> PrometheusStats:
        """
        异步获取 Prometheus 格式统计信息

        Returns:
            PrometheusStats 实例
        """
        request = GetPrometheusStatsRequest()
        self._build_request(request)

        response_data = await self._call_rpc(
            self.METHOD_GET_PROMETHEUS_STATS,
            request.SerializeToString()
        )

        response = GetPrometheusStatsResponse()
        response.ParseFromString(response_data)

        return PrometheusStats(text=response.prometheus_text)