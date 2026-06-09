"""
音频文件数据模型

定义音频文件的基本属性和验证逻辑
"""
from dataclasses import dataclass
from pathlib import Path


@dataclass
class AudioFile:
    """
    音频文件数据类
    
    表示一个音频文件，包含文件路径和格式信息
    
    Attributes:
        file_path: 音频文件的完整路径
        format: 音频格式（mp3, wav, flac, m4a）
    """
    file_path: str
    format: str
    
    def __post_init__(self):
        """初始化后验证格式有效性"""
        # 支持的音频格式列表
        valid_formats = ['mp3', 'wav', 'flac', 'm4a']
        if self.format.lower() not in valid_formats:
            raise ValueError(f"Unsupported format: {self.format}. Supported formats: {valid_formats}")
        # 统一转为小写存储
        self.format = self.format.lower()
    
    @property
    def filename(self) -> str:
        """获取文件名（包含扩展名）"""
        return Path(self.file_path).name
    
    @property
    def directory(self) -> str:
        """获取文件所在目录路径"""
        return str(Path(self.file_path).parent)
    
    @property
    def name_without_extension(self) -> str:
        """获取不含扩展名的文件名"""
        return Path(self.file_path).stem
