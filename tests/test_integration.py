"""
集成测试模块

测试完整的音频转换工作流程
"""
import pytest
import shutil
import subprocess
import tempfile
import os
from pydub import AudioSegment
from src.models.audio_file import AudioFile
from src.models.conversion_params import ConversionParams
from src.utils.conversion_engine import ConversionEngine


def _is_ffmpeg_available():
    """检查ffmpeg是否可用"""
    try:
        result = subprocess.run(['ffmpeg', '-version'],
                                capture_output=True, text=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False


# ffmpeg是否可用的标志
ffmpeg_available = _is_ffmpeg_available()


class TestIntegration:
    """集成测试类"""

    @pytest.mark.skipif(not ffmpeg_available, reason="ffmpeg未安装，无法执行MP3转换")
    def test_full_conversion_workflow(self):
        """
        测试完整的音频转换工作流程（WAV -> MP3）

        验证从WAV到MP3的转换过程，包括：
        1. 创建有效的音频数据
        2. 执行转换
        3. 验证输出文件存在且有效
        """
        # 创建有效的音频数据
        # 生成1秒的静音音频
        audio = AudioSegment.silent(duration=1000)  # 1秒

        # 保存为临时WAV文件
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f:
            temp_path = f.name
            audio.export(temp_path, format='wav')

        result = None
        try:
            # 创建AudioFile对象
            audio_file = AudioFile(temp_path, 'wav')

            # 创建转换参数
            params = ConversionParams(target_format='mp3')

            # 创建转换引擎
            engine = ConversionEngine()

            # 执行转换
            result = engine.convert_file(audio_file, params)

            # 验证结果
            assert result.success is True
            assert result.output_file is not None
            assert os.path.exists(result.output_file)

            # 验证输出文件是有效的MP3
            output_audio = AudioSegment.from_mp3(result.output_file)
            assert len(output_audio) > 0
        finally:
            # 清理临时文件
            if os.path.exists(temp_path):
                os.unlink(temp_path)
            if result and result.output_file and os.path.exists(result.output_file):
                os.unlink(result.output_file)

    def test_conversion_workflow_wav_to_wav(self):
        """
        测试完整的音频转换工作流程（WAV -> WAV，无需ffmpeg）

        验证转换引擎的完整工作流程，包括：
        1. 创建有效的音频数据
        2. 应用转换参数（采样率、声道数）
        3. 验证输出文件存在且有效
        """
        # 创建有效的音频数据：1秒静音
        audio = AudioSegment.silent(duration=1000)

        # 保存为临时WAV文件
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f:
            temp_path = f.name
            audio.export(temp_path, format='wav')

        result = None
        try:
            # 创建AudioFile对象
            audio_file = AudioFile(temp_path, 'wav')

            # 创建转换参数：转换为WAV，单声道，22050Hz
            params = ConversionParams(
                target_format='wav',
                sample_rate=22050,
                channels=1
            )

            # 创建转换引擎
            engine = ConversionEngine()

            # 执行转换
            result = engine.convert_file(audio_file, params)

            # 验证结果
            assert result.success is True
            assert result.output_file is not None
            assert os.path.exists(result.output_file)

            # 验证输出文件是有效的WAV
            output_audio = AudioSegment.from_wav(result.output_file)
            assert len(output_audio) > 0

            # 验证参数被正确应用
            assert output_audio.frame_rate == 22050
            assert output_audio.channels == 1
        finally:
            # 清理临时文件
            if os.path.exists(temp_path):
                os.unlink(temp_path)
            if result and result.output_file and os.path.exists(result.output_file):
                os.unlink(result.output_file)

    def test_conversion_engine_creation(self):
        """
        测试转换引擎能正确创建实例
        """
        engine = ConversionEngine()
        assert engine is not None
        assert hasattr(engine, 'convert_file')
        assert hasattr(engine, 'convert_batch')
        assert hasattr(engine, 'chunk_duration_ms')