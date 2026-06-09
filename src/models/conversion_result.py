"""
转换结果数据模型

定义音频格式转换的结果信息
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class ConversionResult:
    """
    转换结果数据类
    
    表示音频格式转换的结果，包含成功状态和输出信息
    
    Attributes:
        source_file: 源文件路径
        output_file: 输出文件路径（成功时设置）
        success: 转换是否成功
        error_message: 错误信息（失败时设置）
    """
    source_file: str
    output_file: Optional[str]
    success: bool
    error_message: Optional[str]