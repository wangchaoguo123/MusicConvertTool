"""
模型层单元测试

测试音频文件、转换参数、转换任务和转换结果的数据模型
"""
import pytest
import tempfile
import os
from src.models.audio_file import AudioFile
from src.models.conversion_params import ConversionParams
from src.models.conversion_task import ConversionTask
from src.models.conversion_result import ConversionResult


def test_audio_file_creation():
    """测试AudioFile对象创建和属性访问"""
    # 创建临时文件用于测试
    with tempfile.NamedTemporaryFile(suffix='.mp3', delete=False) as f:
        temp_path = f.name
    
    try:
        audio_file = AudioFile(temp_path, "mp3")
        assert audio_file.file_path == temp_path
        assert audio_file.format == "mp3"
    finally:
        # 清理临时文件
        if os.path.exists(temp_path):
            os.unlink(temp_path)


def test_audio_file_invalid_format():
    """测试AudioFile拒绝不支持的格式"""
    with tempfile.NamedTemporaryFile(suffix='.txt', delete=False) as f:
        temp_path = f.name
    
    try:
        with pytest.raises(ValueError):
            AudioFile(temp_path, "txt")
    finally:
        if os.path.exists(temp_path):
            os.unlink(temp_path)


def test_conversion_params_defaults():
    """测试ConversionParams默认参数值"""
    params = ConversionParams()
    assert params.target_format == 'mp3'
    assert params.bitrate == '192k'
    assert params.sample_rate == 44100
    assert params.channels == 2


def test_conversion_params_custom():
    """测试ConversionParams自定义参数值"""
    params = ConversionParams(target_format='wav', bitrate='320k', sample_rate=48000, channels=1)
    assert params.target_format == 'wav'
    assert params.bitrate == '320k'
    assert params.sample_rate == 48000
    assert params.channels == 1


def test_conversion_task_creation():
    """测试ConversionTask对象创建和状态管理"""
    # 创建临时文件用于测试
    with tempfile.NamedTemporaryFile(suffix='.mp3', delete=False) as f:
        temp_path = f.name
    
    try:
        audio_file = AudioFile(temp_path, "mp3")
        params = ConversionParams(target_format='wav')
        task = ConversionTask(audio_file, params)
        assert task.source_file == audio_file
        assert task.params == params
        assert task.status == 'pending'
        
        # 测试状态转换
        task.mark_processing()
        assert task.status == 'processing'
        
        task.mark_completed("/path/to/output.wav")
        assert task.status == 'completed'
        assert task.output_file == "/path/to/output.wav"
        
        # 测试失败状态
        task2 = ConversionTask(audio_file, params)
        task2.mark_failed("Conversion failed")
        assert task2.status == 'failed'
        assert task2.error_message == "Conversion failed"
    finally:
        if os.path.exists(temp_path):
            os.unlink(temp_path)


def test_conversion_result_success():
    """测试ConversionResult成功状态"""
    result = ConversionResult(
        source_file="/path/to/source.mp3",
        output_file="/path/to/output.wav",
        success=True,
        error_message=None
    )
    assert result.success is True
    assert result.error_message is None


def test_conversion_result_failure():
    """测试ConversionResult失败状态"""
    result = ConversionResult(
        source_file="/path/to/source.mp3",
        output_file=None,
        success=False,
        error_message="File not found"
    )
    assert result.success is False
    assert result.error_message == "File not found"
