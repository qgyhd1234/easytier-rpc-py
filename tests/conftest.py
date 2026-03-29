"""
pytest 配置文件

注册公共 fixtures。
"""

from tests.mocks.fixtures import (
    sample_tunnel_header,
    sample_peer_manager_header,
    sample_rpc_packet,
    sample_zc_packet,
    create_response_packet,
)

# 注册 fixtures
pytest_plugins = ["tests.mocks.fixtures"]