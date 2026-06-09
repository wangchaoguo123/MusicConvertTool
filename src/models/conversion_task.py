"""
转换任务数据模型

定义音频格式转换任务的状态和属性
"""
from dataclasses import dataclass
from src.models.audio_file import AudioFile
from src.models.conversion_params import ConversionParams


@dataclass
class ConversionTask:
    """
    转换任务数据类
    
    表示一个音频格式转换任务，包含源文件、参数和状态信息
    
    Attributes:
        source_file: 源音频文件
        params: 转换参数
        status: 任务状态（pending, processing, completed, failed）
        output_file: 输出文件路径（转换完成后设置）
        error_message: 错误信息（转换失败时设置）
    """
    source_file: AudioFile
    params: ConversionParams
    status: str = 'pending'  # pending, processing, completed, failed
    output_file: str = None
    error_message: str = None
    
    def mark_processing(self):
        """标记任务为处理中状态"""
        self.status = 'processing'
    
    def mark_completed(self, output_file: str):
        """
        标记任务为完成状态
        
        Args:
            output_file: 输出文件路径
        """
        self.status = 'completed'
        self.output_file = output_file
    
    def mark_failed(self, error_message: str):
        """
        标记任务为失败状态
        
        Args:
            error_message: 错误信息
        """
        self.status = 'failed'
        self.error_message = error_message