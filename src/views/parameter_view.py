import tkinter as tk
from tkinter import ttk


class ParameterView:
    """
    参数视图类，负责音频转换参数的设置和显示
    
    属性:
        frame: 主框架实例
        format_var: 目标格式变量
        bitrate_var: 比特率变量
        sample_rate_var: 采样率变量
        channels_var: 声道数变量
    """
    
    def __init__(self, parent):
        """
        初始化参数视图
        
        Args:
            parent: 父容器组件
        """
        self.frame = parent
        self.frame.pack(fill=tk.X)
        
        self._create_widgets()
    
    def _create_widgets(self):
        """
        创建参数视图的所有GUI组件
        """
        # 目标格式选择
        format_frame = ttk.Frame(self.frame)
        format_frame.pack(fill=tk.X, pady=2)
        
        ttk.Label(format_frame, text="目标格式:").pack(side=tk.LEFT)
        self.format_var = tk.StringVar(value="mp3")
        self.format_combo = ttk.Combobox(format_frame, textvariable=self.format_var, 
                                        values=["mp3", "wav", "flac", "m4a"], state="readonly")
        self.format_combo.pack(side=tk.RIGHT, fill=tk.X, expand=True)
        
        # 比特率选择
        bitrate_frame = ttk.Frame(self.frame)
        bitrate_frame.pack(fill=tk.X, pady=2)
        
        ttk.Label(bitrate_frame, text="比特率:").pack(side=tk.LEFT)
        self.bitrate_var = tk.StringVar(value="192k")
        self.bitrate_combo = ttk.Combobox(bitrate_frame, textvariable=self.bitrate_var,
                                         values=["128k", "192k", "256k", "320k"], state="readonly")
        self.bitrate_combo.pack(side=tk.RIGHT, fill=tk.X, expand=True)
        
        # 采样率选择
        sample_rate_frame = ttk.Frame(self.frame)
        sample_rate_frame.pack(fill=tk.X, pady=2)
        
        ttk.Label(sample_rate_frame, text="采样率:").pack(side=tk.LEFT)
        self.sample_rate_var = tk.StringVar(value="44100")
        self.sample_rate_combo = ttk.Combobox(sample_rate_frame, textvariable=self.sample_rate_var,
                                             values=["22050", "44100", "48000"], state="readonly")
        self.sample_rate_combo.pack(side=tk.RIGHT, fill=tk.X, expand=True)
        
        # 声道数选择
        channels_frame = ttk.Frame(self.frame)
        channels_frame.pack(fill=tk.X, pady=2)
        
        ttk.Label(channels_frame, text="声道数:").pack(side=tk.LEFT)
        self.channels_var = tk.StringVar(value="2")
        self.channels_combo = ttk.Combobox(channels_frame, textvariable=self.channels_var,
                                          values=["1", "2"], state="readonly")
        self.channels_combo.pack(side=tk.RIGHT, fill=tk.X, expand=True)
    
    def get_parameters(self):
        """
        获取当前设置的转换参数
        
        Returns:
            包含转换参数的字典，包括target_format, bitrate, sample_rate, channels
        """
        return {
            'target_format': self.format_var.get(),
            'bitrate': self.bitrate_var.get(),
            'sample_rate': int(self.sample_rate_var.get()),
            'channels': int(self.channels_var.get())
        }