"""
进度管理器模块

负责管理和更新转换进度显示
"""


class ProgressManager:
    """
    进度管理器类，负责管理转换进度的显示
    
    提供文件进度和批量进度的更新功能
    """
    
    def __init__(self, view):
        """
        初始化进度管理器
        
        Args:
            view: 主视图实例，用于更新进度显示
        """
        self.view = view
        self.current_file = None
    
    def update_progress(self, current, total):
        """
        更新进度（规格要求的方法）
        
        Args:
            current: 当前进度值
            total: 总进度值
        """
        if self.view and hasattr(self.view, 'progress_view'):
            progress_value = 0  # 默认值
            if total > 0:
                progress_value = int((current / total) * 100)
                self.view.progress_view.update_progress(progress_value)
                
                # 更新状态文本
                if self.current_file:
                    self.view.progress_view.update_status(f"正在转换 {self.current_file}: {progress_value}%")
                else:
                    self.view.progress_view.update_status(f"正在处理: {current}/{total}")
    
    def update_file_progress(self, current_ms, total_ms):
        """
        更新文件内进度
        
        Args:
            current_ms: 当前处理的毫秒数
            total_ms: 音频总时长（毫秒）
        """
        if self.view and hasattr(self.view, 'progress_view'):
            progress_value = 0  # 默认值
            if total_ms > 0:
                progress_value = int((current_ms / total_ms) * 100)
                self.view.progress_view.update_progress(progress_value)
                
                # 更新状态文本
                if self.current_file:
                    self.view.progress_view.update_status(f"正在转换 {self.current_file}: {progress_value}%")
    
    def update_batch_progress(self, current_file_index, total_files):
        """
        更新批量转换进度
        
        Args:
            current_file_index: 当前完成的文件索引
            total_files: 总文件数
        """
        if self.view and hasattr(self.view, 'progress_view'):
            self.view.progress_view.update_status(f"正在处理文件 {current_file_index}/{total_files}")
    
    def set_current_file(self, filename):
        """
        设置当前正在转换的文件名
        
        Args:
            filename: 文件名
        """
        self.current_file = filename
    
    def update_status(self, message):
        """
        更新状态消息
        
        Args:
            message: 状态消息
        """
        if self.view and hasattr(self.view, 'progress_view'):
            self.view.progress_view.update_status(message)
    
    def reset(self):
        """
        重置进度状态
        """
        if self.view and hasattr(self.view, 'progress_view'):
            self.view.progress_view.reset()
            self.current_file = None