"""
依赖检查器模块

检查系统依赖是否满足音频转换要求
"""
import subprocess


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
        检查ffmpeg是否在PATH中
        
        Returns:
            bool: 是否可用
        """
        try:
            # 检查ffmpeg是否在PATH中
            result = subprocess.run(['ffmpeg', '-version'], 
                                  capture_output=True, text=True)
            return result.returncode == 0
        except FileNotFoundError:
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