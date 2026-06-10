"""
错误控制器模块

负责处理应用程序中的错误和异常
"""
import os
from tkinter import messagebox
import logging
from datetime import datetime
from pathlib import Path


class ErrorController:
    """
    错误控制器类，负责错误处理和日志记录
    
    提供文件错误处理、错误汇总显示和错误日志记录功能
    
    属性:
        view: 主视图实例
        errors: 错误信息列表
    """
    
    def __init__(self, view):
        """
        初始化错误控制器
        
        Args:
            view: 主视图实例
        """
        # 保存视图引用
        self.view = view
        
        # 初始化错误列表
        self.errors = []
        
        # 初始化日志记录器
        self.logger = None
        self._setup_logging()
    
    def _setup_logging(self):
        """
        设置日志记录配置
        
        配置日志文件和日志格式，日志文件存储在用户目录下的配置文件夹中
        使用独立的 logger 避免重复配置
        """
        # 获取日志文件路径（用户目录/.music_converter/logs/app.log）
        log_dir = Path.home() / '.music_converter' / 'logs'
        log_dir.mkdir(parents=True, exist_ok=True)
        log_file = log_dir / 'app.log'
        
        # 创建独立的 logger
        self.logger = logging.getLogger('music_converter')
        self.logger.setLevel(logging.ERROR)
        
        # 避免重复添加 handler
        if not self.logger.handlers:
            # 创建文件 handler
            file_handler = logging.FileHandler(str(log_file), encoding='utf-8')
            file_handler.setLevel(logging.ERROR)
            
            # 创建日志格式
            formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
            file_handler.setFormatter(formatter)
            
            # 添加 handler 到 logger
            self.logger.addHandler(file_handler)
    
    def handle_file_error(self, file_path, error):
        """
        处理文件相关错误
        
        Args:
            file_path: 出错的文件路径
            error: 错误对象或错误信息
        """
        # 创建错误信息字典
        error_info = {
            'file': file_path,
            'error': str(error),
            'timestamp': datetime.now().isoformat()
        }
        
        # 添加到错误列表
        self.errors.append(error_info)
        
        # 记录错误日志
        self.log_error(error_info)
        
        # 显示简要错误提示
        messagebox.showerror("文件错误", f"处理文件时出错:\n{file_path}\n{error}")
    
    def show_error_summary(self):
        """
        显示错误汇总对话框
        
        将所有错误信息汇总后显示给用户
        """
        # 如果没有错误，直接返回
        if not self.errors:
            return
        
        # 构建错误汇总消息
        error_message = "转换过程中出现以下错误:\n\n"
        for error in self.errors:
            error_message += f"文件: {error['file']}\n错误: {error['error']}\n\n"
        
        # 显示错误汇总对话框
        messagebox.showerror("错误汇总", error_message)
    
    def log_error(self, error_info):
        """
        记录错误信息到日志文件
        
        Args:
            error_info: 错误信息字典
        """
        # 使用独立的 logger 记录错误
        if self.logger:
            self.logger.error(f"文件: {error_info['file']}, 错误: {error_info['error']}")
    
    def clear_errors(self):
        """
        清空错误列表
        """
        # 重置错误列表
        self.errors = []
