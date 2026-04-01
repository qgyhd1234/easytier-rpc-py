"""
DNS 数据模型

定义 Magic DNS 相关的数据模型。
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from easytier_rpc.proto.magic_dns_pb2 import (
        DnsRecordA as PbDnsRecordA,
        DnsRecordSOA as PbDnsRecordSOA,
        DnsRecordList as PbDnsRecordList,
        GetDnsRecordResponse as PbGetDnsRecordResponse,
    )


@dataclass
class DnsRecordA:
    """
    DNS A 记录

    表示 IPv4 地址记录。
    """
    name: str
    value: str
    ttl: int

    @staticmethod
    def from_pb(record_pb: 'PbDnsRecordA') -> 'DnsRecordA':
        """
        从 Protobuf 消息创建
        """
        value = ""
        if record_pb.HasField('value'):
            # Ipv4Addr 类型
            ip_int = record_pb.value.addr
            value = f"{(ip_int >> 24) & 0xFF}.{(ip_int >> 16) & 0xFF}.{(ip_int >> 8) & 0xFF}.{ip_int & 0xFF}"

        return DnsRecordA(
            name=record_pb.name or "",
            value=value,
            ttl=record_pb.ttl
        )


@dataclass
class DnsRecordSOA:
    """
    DNS SOA 记录

    表示授权起始记录。
    """
    name: str
    value: str

    @staticmethod
    def from_pb(record_pb: 'PbDnsRecordSOA') -> 'DnsRecordSOA':
        """
        从 Protobuf 消息创建
        """
        return DnsRecordSOA(
            name=record_pb.name or "",
            value=record_pb.value or ""
        )


@dataclass
class DnsRecord:
    """
    DNS 记录

    表示单个 DNS 记录（A 或 SOA）。
    """
    record_type: str  # "A" or "SOA"
    a_record: Optional[DnsRecordA] = None
    soa_record: Optional[DnsRecordSOA] = None


@dataclass
class DnsRecordList:
    """
    DNS 记录列表

    表示某个区域的 DNS 记录集合。
    """
    records: List[DnsRecord]

    @staticmethod
    def from_pb(list_pb: 'PbDnsRecordList') -> 'DnsRecordList':
        """
        从 Protobuf 消息创建
        """
        records = []
        for record in list_pb.records:
            if record.HasField('a'):
                records.append(DnsRecord(
                    record_type="A",
                    a_record=DnsRecordA.from_pb(record.a)
                ))
            elif record.HasField('soa'):
                records.append(DnsRecord(
                    record_type="SOA",
                    soa_record=DnsRecordSOA.from_pb(record.soa)
                ))
        return DnsRecordList(records=records)


@dataclass
class DnsRecordsMap:
    """
    DNS 记录映射

    表示所有区域的 DNS 记录。
    """
    records: Dict[str, DnsRecordList]

    @staticmethod
    def from_pb(resp_pb: 'PbGetDnsRecordResponse') -> 'DnsRecordsMap':
        """
        从 Protobuf 消息创建
        """
        records = {}
        for zone, record_list in resp_pb.records.items():
            records[zone] = DnsRecordList.from_pb(record_list)
        return DnsRecordsMap(records=records)