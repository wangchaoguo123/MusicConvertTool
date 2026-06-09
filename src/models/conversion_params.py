"""
转换参数数据模型

定义音频格式转换的参数配置
"""
from dataclasses import dataclass


@dataclass
class ConversionParams:
    """
    转换参数数据类
    
    包含音频格式转换所需的所有参数
    
    Attributes:
        target_format: 目标音频格式（mp3, wav, flac, m4a）
        bitrate: 比特率（128k, 192k, 256k, 320k）
        sample_rate: 采样率（22050, 44100, 48000）
        channels: 声道数（1=单声道, 2=立体声）
    """
    target_format: str = 'mp3'
    bitrate: str = '192k'
    sample_rate: int = 44100
    channels: int = 2
    
    def __post_init__(self):
        """初始化后验证参数有效性"""
        # 验证目标格式
        valid_formats = ['mp3', 'wav', 'flac', 'm4a']
        if self.target_format.lower() not in valid_formats:
            raise ValueError(f"Unsupported format: {self.target_format}. Supported formats: {valid_formats}")
        self.target_format = self.target_format.lower()
        
        # 验证比特率
        valid_bitrates = ['128k', '192k', '256k', '320k']
        if self.bitrate not in valid_bitrates:
            raise ValueError(f"Unsupported bitrate: {self.bitrate}. Supported bitrates: {valid_bitrates}")
        
        # 验证采样率
        valid_sample_rates = [22050, 44100, 48000]
        if self.sample_rate not in valid_sample_rates:
            raise ValueError(f"Unsupported sample rate: {self.sample_rate}. Supported sample rates: {valid_sample_rates}")
        
        # 验证声道数
        if self.channels not in [1, 2]:
            raise ValueError(f"Unsupported channels: {self.channels}. Supported channels: 1, 2")