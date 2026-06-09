import tkinter as tk
from tkinter import ttk


class ProgressView:
    """
    进度视图类，负责显示转换进度和状态信息
    
    属性:
        frame: 主框架实例
        progress_bar: 进度条组件
        status_label: 状态标签
        output_path_label: 输出路径标签
    """
    
    def __init__(self, parent):
        """
        初始化进度视图
        
        Args:
            parent: 父容器组件
        """
        self.frame = parent
        self.frame.pack(fill=tk.X)
        
        self._create_widgets()
    
    def _create_widgets(self):
        """
        创建进度视图的所有GUI组件
        """
        # 进度条，显示转换进度
        self.progress_bar = ttk.Progressbar(self.frame, mode='determinate')
        self.progress_bar.pack(fill=tk.X, pady=(0, 5))
        
        # 状态标签，显示当前操作状态
        self.status_label = ttk.Label(self.frame, text="就绪")
        self.status_label.pack(fill=tk.X)
        
        # 输出路径显示标签，显示转换后的文件保存位置
        self.output_path_label = ttk.Label(self.frame, text="输出路径: 未设置")
        self.output_path_label.pack(fill=tk.X, pady=(5, 0))
    
    def update_progress(self, value, maximum=100):
        """
        更新进度条显示
        
        Args:
            value: 当前进度值
            maximum: 最大进度值，默认为100
        """
        self.progress_bar['maximum'] = maximum
        self.progress_bar['value'] = value
    
    def update_status(self, text):
        """
        更新状态标签文本
        
        Args:
            text: 要显示的状态文本
        """
        self.status_label.config(text=text)
    
    def update_output_path(self, path):
        """
        更新输出路径显示
        
        Args:
            path: 输出文件路径
        """
        self.output_path_label.config(text=f"输出路径: {path}")
    
    def reset(self):
        """
        重置进度视图到初始状态
        """
        self.progress_bar['value'] = 0
        self.status_label.config(text="就绪")
        self.output_path_label.config(text="输出路径: 未设置")