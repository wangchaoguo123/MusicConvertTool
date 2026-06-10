"""
依赖检查器模块

检查系统依赖是否满足音频转换要求
"""
import subprocess
import shutil


class DependencyChecker:
    """
    依赖检查器类，负责检查系统依赖
    
    检查pydub和ffmpeg等依赖是否安装
    """
    
    def __init__(self):
        """初始化依赖检查器"""
        self.dependencies = {
            'pydub': self._check_pydub,
            'ffmpeg': self._check_ffmpeg
        }
    
    def check_all(self):
        """
        检查所有依赖
        
        Returns:
            缺失的依赖列表
        """
        missing = []
        for name, check_func in self.dependencies.items():
            if not check_func():
                missing.append(name)
        return missing
    
    def _check_pydub(self):
        """
        检查pydub是否安装
        
        Returns:
            bool: 是否安装
        """
        try:
            import pydub
            return True
        except ImportError:
            return False
    
    def _check_ffmpeg(self):
        """
        检查ffmpeg是否在系统PATH中可用
        
        使用shutil.which查找ffmpeg可执行文件，然后验证其是否能正常运行
        
        Returns:
            bool: 是否可用
        """
        # 使用shutil.which从系统PATH中查找ffmpeg
        ffmpeg_path = shutil.which('ffmpeg')
        
        if ffmpeg_path is None:
            return False
        
        try:
            # 验证找到的ffmpeg是否能正常运行
            result = subprocess.run([ffmpeg_path, '-version'], 
                                  capture_output=True, text=True)
            return result.returncode == 0
        except (FileNotFoundError, OSError):
            return False
    
    def get_installation_instructions(self):
        """
        获取安装说明
        
        Returns:
            安装说明列表
        """
        instructions = []
        if not self._check_pydub():
            instructions.append("安装pydub: pip install pydub")
        if not self._check_ffmpeg():
            instructions.append("安装ffmpeg: 请访问 https://ffmpeg.org/download.html")
        return instructions