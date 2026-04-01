"""
外部网络数据模型

定义外部网络相关的数据模型。
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from easytier_rpc.proto.api_instance_pb2 import (
        ForeignNetworkEntryPb as PbForeignNetworkEntry,
        ListGlobalForeignNetworkResponse as PbListGlobalForeignNetworkResponse,
        TrustedKeyInfoPb as PbTrustedKeyInfo,
    )

from easytier_rpc.api.models.common import Peer


@dataclass
class TrustedKeyInfo:
    """
    可信密钥信息
    """
    pubkey: bytes
    source: int
    expiry_unix: Optional[int]

    @staticmethod
    def from_pb(info_pb: 'PbTrustedKeyInfo') -> 'TrustedKeyInfo':
        return TrustedKeyInfo(
            pubkey=info_pb.pubkey,
            source=info_pb.source,
            expiry_unix=info_pb.expiry_unix if info_pb.HasField('expiry_unix') else None
        )


@dataclass
class ForeignNetworkEntry:
    """
    外部网络条目

    表示一个外部网络的信息。
    """
    network_name: str
    peers: List[Peer]
    network_secret_digest: bytes
    my_peer_id_for_this_network: int
    trusted_keys: List[TrustedKeyInfo]

    @staticmethod
    def from_pb(entry_pb: 'PbForeignNetworkEntry', network_name: str) -> 'ForeignNetworkEntry':
        """
        从 Protobuf 消息创建
        """
        peers = [Peer.from_pb(p) for p in entry_pb.peers]
        trusted_keys = [TrustedKeyInfo.from_pb(k) for k in entry_pb.trusted_keys]

        return ForeignNetworkEntry(
            network_name=network_name,
            peers=peers,
            network_secret_digest=entry_pb.network_secret_digest,
            my_peer_id_for_this_network=entry_pb.my_peer_id_for_this_network,
            trusted_keys=trusted_keys
        )


@dataclass
class OneForeignNetwork:
    """
    单个外部网络信息（全局）
    """
    network_name: str
    peer_ids: List[int]
    last_updated: str
    version: int

    @staticmethod
    def from_pb(one_pb) -> 'OneForeignNetwork':
        return OneForeignNetwork(
            network_name=one_pb.network_name or "",
            peer_ids=list(one_pb.peer_ids) if one_pb.peer_ids else [],
            last_updated=one_pb.last_updated or "",
            version=one_pb.version
        )


@dataclass
class GlobalForeignNetworks:
    """
    全局外部网络信息

    按节点 ID 组织的外部网络信息。
    """
    networks: List[OneForeignNetwork]

    @staticmethod
    def from_pb(fn_pb) -> 'GlobalForeignNetworks':
        networks = [OneForeignNetwork.from_pb(n) for n in fn_pb.foreign_networks]
        return GlobalForeignNetworks(networks=networks)


@dataclass
class GlobalForeignNetworkMap:
    """
    全局外部网络映射

    按节点 ID 组织的外部网络映射。
    """
    networks_by_peer: Dict[int, GlobalForeignNetworks]

    @staticmethod
    def from_pb(resp_pb: 'PbListGlobalForeignNetworkResponse') -> 'GlobalForeignNetworkMap':
        networks_by_peer = {}
        for peer_id, fn in resp_pb.foreign_networks.items():
            networks_by_peer[peer_id] = GlobalForeignNetworks.from_pb(fn)
        return GlobalForeignNetworkMap(networks_by_peer=networks_by_peer)