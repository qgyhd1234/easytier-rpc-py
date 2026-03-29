"""
压缩处理器

支持 Zstd 压缩算法。
"""

import logging
from typing import Optional

from easytier_rpc.protocol.types import CompressionAlgo

logger = logging.getLogger(__name__)


class CompressionHandler:
    """
    Zstd 压缩处理器
    
    提供数据压缩和解压缩功能，支持与 Protobuf CompressionAlgoPb 的映射。
    """
    
    def __init__(self, algo: CompressionAlgo = CompressionAlgo.Zstd):
        """
        初始化压缩处理器
        
        Args:
            algo: 压缩算法类型，默认 Zstd
        """
        self._algo = algo
        self._zstd_available = self._check_zstd_available()
    
    def _check_zstd_available(self) -> bool:
        """
        检查 zstandard 库是否可用
        
        Returns:
            True 如果 zstandard 已安装
        """
        try:
            import zstandard
            return True
        except ImportError:
            logger.warning("zstandard 库未安装，压缩功能不可用")
            return False
    
    def compress(self, data: bytes) -> bytes:
        """
        压缩数据
        
        Args:
            data: 待压缩数据
            
        Returns:
            压缩后的数据
            
        Raises:
            RuntimeError: 如果压缩库不可用
        """
        if self._algo == CompressionAlgo.NoneAlgo:
            return data
        
        if not self._zstd_available:
            raise RuntimeError("zstandard 库未安装，无法压缩数据")
        
        import zstandard
        compressor = zstandard.ZstdCompressor()
        return compressor.compress(data)
    
    def decompress(self, data: bytes) -> bytes:
        """
        解压数据
        
        Args:
            data: 待解压数据
            
        Returns:
            解压后的数据
            
        Raises:
            RuntimeError: 如果压缩库不可用
        """
        if self._algo == CompressionAlgo.NoneAlgo:
            return data
        
        if not self._zstd_available:
            raise RuntimeError("zstandard 库未安装，无法解压数据")
        
        import zstandard
        decompressor = zstandard.ZstdDecompressor()
        return decompressor.decompress(data)
    
    def get_algo(self) -> int:
        """
        获取当前压缩算法的 Protobuf 值
        
        Returns:
            CompressionAlgoPb 对应的整数值
        """
        from easytier_rpc.proto import common_pb2
        
        if self._algo == CompressionAlgo.Zstd:
            return common_pb2.CompressionAlgoPb.Zstd
        else:
            return getattr(common_pb2.CompressionAlgoPb, 'None')
    
    def get_accepted_algo(self) -> int:
        """
        获取支持的压缩算法位掩码
        
        Returns:
            支持的压缩算法位掩码
        """
        # 位掩码表示支持的算法
        if self._zstd_available:
            return (1 << CompressionAlgo.Zstd.value) | (1 << CompressionAlgo.NoneAlgo.value)
        else:
            return 1 << CompressionAlgo.NoneAlgo.value
    
    @staticmethod
    def algo_from_pb(algo_value: int) -> CompressionAlgo:
        """
        从 Protobuf 值转换为 CompressionAlgo
        
        Args:
            algo_value: Protobuf CompressionAlgoPb 值
            
        Returns:
            CompressionAlgo 枚举值
        """
        from easytier_rpc.proto import common_pb2
        
        if algo_value == common_pb2.CompressionAlgoPb.Zstd:
            return CompressionAlgo.Zstd
        else:
            return CompressionAlgo.NoneAlgo
    
    @property
    def algo(self) -> CompressionAlgo:
        """当前压缩算法"""
        return self._algo
    
    @property
    def available(self) -> bool:
        """压缩功能是否可用"""
        return self._zstd_available or self._algo == CompressionAlgo.NoneAlgo