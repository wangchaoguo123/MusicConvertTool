"""
主控制器模块

负责协调各个子控制器和视图之间的交互
"""
import tkinter as tk
from src.views.main_view import MainView
from src.controllers.file_controller import FileController
from src.controllers.conversion_controller import ConversionController
from src.controllers.error_controller import ErrorController


class MainController:
    """
    主控制器类，负责应用程序的整体流程控制
    
    协调文件控制器、转换控制器和错误控制器的工作
    
    属性:
        root: tkinter主窗口实例
        view: 主视图实例
        file_controller: 文件控制器实例
        conversion_controller: 转换控制器实例
        error_controller: 错误控制器实例
    """
    
    def __init__(self, root):
        """
        初始化主控制器
        
        Args:
            root: tkinter主窗口实例
        """
        # 保存主窗口引用
        self.root = root
        
        # 创建主视图
        self.view = MainView(root)
        
        # 创建各个子控制器
        self.file_controller = FileController(self.view)
        self.conversion_controller = ConversionController(self)  # 传递self以便访问其他控制器
        self.error_controller = ErrorController(self.view)
        
        # 设置事件处理器
        self._setup_event_handlers()
    
    def _setup_event_handlers(self):
        """
        设置GUI组件的事件处理器
        
        将视图中的按钮点击事件绑定到相应的控制器方法
        """
        # 绑定文件选择按钮事件到文件控制器的select_files方法
        self.view.file_frame.select_button.config(command=self.file_controller.select_files)
        
        # 绑定转换按钮事件到转换控制器的start_conversion方法
        self.view.button_frame.convert_button.config(command=self.conversion_controller.start_conversion)
    
    def run(self):
        """
        启动应用程序主循环
        """
        self.root.mainloop()
