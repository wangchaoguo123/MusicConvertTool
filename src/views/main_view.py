import tkinter as tk
from tkinter import ttk


class MainView:
    """
    主视图类，负责应用程序主窗口的布局和组件管理
    
    属性:
        root: tkinter主窗口实例
        default_font: 默认字体设置
        file_frame: 文件选择区域框架
        param_frame: 参数设置区域框架
        progress_frame: 进度显示区域框架
        button_frame: 操作按钮区域框架
    """
    
    def __init__(self, root):
        """
        初始化主视图
        
        Args:
            root: tkinter主窗口实例
        """
        self.root = root
        self.root.title("音乐格式转换器")
        self.root.geometry("500x300")
        self.root.minsize(500, 300)
        
        # 设置默认字体为10pt，确保界面一致性
        self.default_font = ('TkDefaultFont', 10)
        self.root.option_add('*Font', self.default_font)
        
        self._create_widgets()
    
    def _create_widgets(self):
        """
        创建主窗口的所有GUI组件
        """
        # 主框架，提供内边距
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 文件选择区域，使用LabelFrame进行分组
        self.file_frame = ttk.LabelFrame(main_frame, text="文件选择", padding="5")
        self.file_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 文件选择按钮，触发文件选择对话框
        self.file_frame.select_button = ttk.Button(self.file_frame, text="选择音频文件")
        self.file_frame.select_button.pack(fill=tk.X)
        
        # 参数设置区域，用于配置转换参数
        self.param_frame = ttk.LabelFrame(main_frame, text="参数设置", padding="5")
        self.param_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 进度显示区域，显示转换进度
        self.progress_frame = ttk.LabelFrame(main_frame, text="转换进度", padding="5")
        self.progress_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 操作按钮区域，包含转换等操作按钮
        self.button_frame = ttk.Frame(main_frame)
        self.button_frame.pack(fill=tk.X)
        
        # 转换按钮，触发音频转换操作
        self.button_frame.convert_button = ttk.Button(self.button_frame, text="转换")
        self.button_frame.convert_button.pack(fill=tk.X)