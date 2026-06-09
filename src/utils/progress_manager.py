"""
进度管理器模块

负责管理和更新转换进度显示
"""


class ProgressManager:
    """
    进度管理器类，负责管理转换进度的显示
    
    提供文件进度和批量进度的更新功能
    
    属性:
        view: 主视图实例，用于更新进度显示
    """
    
    def __init__(self, view):
        """
        初始化进度管理器
        
        Args:
            view: 主视图实例
        """
        # 保存视图引用
        self.view = view
        
        # 初始化进度状态
        self.current_file_progress = 0
        self.current_batch_progress = 0
    
    def update_file_progress(self, progress, total=100):
        """
        更新当前文件的转换进度
        
        Args:
            progress: 当前进度值
            total: 总进度值，默认为100
        """
        # 计算进度百分比
        self.current_file_progress = int((progress / total) * 100)
        
        # 更新视图显示
        self._update_progress_display()
    
    def update_batch_progress(self, current, total):
        """
        更新批量转换的整体进度
        
        Args:
            current: 当前完成的文件数
            total: 总文件数
        """
        # 计算批量进度百分比
        if total > 0:
            self.current_batch_progress = int((current / total) * 100)
        else:
            self.current_batch_progress = 0
        
        # 更新视图显示
        self._update_progress_display()
    
    def _update_progress_display(self):
        """
        更新进度显示组件
        
        根据当前进度状态更新视图中的进度条和文本
        """
        # 检查视图是否有进度显示组件
        if self.view and hasattr(self.view, 'progress_frame'):
            # 进度显示逻辑（待实现）
            pass
    
    def reset(self):
        """
        重置进度状态
        
        将所有进度值重置为0
        """
        # 重置进度值
        self.current_file_progress = 0
        self.current_batch_progress = 0
        
        # 更新视图显示
        self._update_progress_display()
