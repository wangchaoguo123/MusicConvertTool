"""
转换引擎模块

提供音频格式转换的核心功能，支持分块处理和进度回调
"""
import os
from pathlib import Path
from typing import Callable, Optional
from pydub import AudioSegment
from src.models.audio_file import AudioFile
from src.models.conversion_params import ConversionParams
from src.models.conversion_result import ConversionResult


class ConversionEngine:
    """
    转换引擎类，负责执行音频格式转换
    
    提供单个文件和批量文件的转换功能，支持分块处理以减少内存占用
    """
    
    def __init__(self):
        """初始化转换引擎"""
        # 分块处理时长（毫秒），默认10秒
        self.chunk_duration_ms = 10000  # 10秒分块
    
    def estimate_duration(self, file_path: str) -> float:
        """
        估算音频文件时长（秒）
        
        Args:
            file_path: 音频文件路径
            
        Returns:
            音频时长（秒），如果无法读取则返回0.0
        """
        try:
            audio = AudioSegment.from_file(file_path)
            return len(audio) / 1000.0  # 转换为秒
        except Exception:
            return 0.0
    
    def convert_file(self, source_file: AudioFile, params: ConversionParams, progress_callback: Optional[Callable[[int, int], None]] = None) -> ConversionResult:
        """
        转换单个音频文件
        
        Args:
            source_file: AudioFile对象，要转换的音频文件
            params: ConversionParams对象，转换参数
            progress_callback: 进度回调函数，签名 (current_ms, total_ms)
            
        Returns:
            ConversionResult对象，包含转换结果信息
        """
        try:
            # 加载音频文件
            audio = AudioSegment.from_file(source_file.file_path)
            
            # 应用参数
            if params.channels == 1:
                audio = audio.set_channels(1)
            elif params.channels == 2:
                audio = audio.set_channels(2)
            
            audio = audio.set_frame_rate(params.sample_rate)
            
            # 生成输出路径
            output_path = f"{source_file.directory}/{source_file.name_without_extension}.{params.target_format}"
            
            # 检查输出目录写入权限
            output_dir = Path(output_path).parent
            if not output_dir.exists():
                raise ValueError(f"输出目录不存在: {output_dir}")
            if not os.access(output_dir, os.W_OK):
                raise ValueError(f"输出目录无写入权限: {output_dir}")
            
            # 分块处理和进度更新
            total_duration_ms = len(audio)
            processed_duration_ms = 0
            
            # 创建空音频段用于拼接
            processed_audio = AudioSegment.empty()
            
            # 分块处理
            for start_ms in range(0, total_duration_ms, self.chunk_duration_ms):
                end_ms = min(start_ms + self.chunk_duration_ms, total_duration_ms)
                chunk = audio[start_ms:end_ms]
                
                # 拼接分块
                processed_audio += chunk
                
                # 更新进度
                processed_duration_ms = end_ms
                if progress_callback:
                    progress_callback(processed_duration_ms, total_duration_ms)
            
            # 导出音频
            processed_audio.export(output_path, format=params.target_format, bitrate=params.bitrate)
            
            return ConversionResult(
                source_file=source_file.file_path,
                output_file=output_path,
                success=True,
                error_message=None
            )
        except Exception as e:
            return ConversionResult(
                source_file=source_file.file_path,
                output_file=None,
                success=False,
                error_message=str(e)
            )
    
    def convert_batch(self, files: list[AudioFile], params: ConversionParams, file_progress_callback: Optional[Callable[[int, int], None]] = None, batch_progress_callback: Optional[Callable[[int, int], None]] = None) -> list[ConversionResult]:
        """
        批量转换音频文件
        
        Args:
            files: AudioFile对象列表，要转换的音频文件列表
            params: ConversionParams对象，转换参数
            file_progress_callback: 文件进度回调函数，签名 (current_ms, total_ms)
            batch_progress_callback: 批量进度回调函数，签名 (current_file_index, total_files)
            
        Returns:
            ConversionResult对象列表
        """
        results = []
        total_files = len(files)
        
        for i, file in enumerate(files):
            # 创建文件级进度回调
            def file_progress(current, total):
                if file_progress_callback:
                    file_progress_callback(current, total)
            
            result = self.convert_file(file, params, file_progress)
            results.append(result)
            
            # 更新批量级进度
            if batch_progress_callback:
                batch_progress_callback(i + 1, total_files)
        
        return results