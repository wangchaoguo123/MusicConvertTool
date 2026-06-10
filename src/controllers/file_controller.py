"""
文件控制器模块

负责处理音频文件的选择、管理和显示
"""
from pathlib import Path
from tkinter import filedialog, messagebox
from src.models.audio_file import AudioFile


class FileController:
    """
    文件控制器类，负责音频文件的管理
    
    处理文件选择、文件列表管理和文件移除等操作
    
    属性:
        view: 主视图实例，用于更新文件列表显示
        files: 已选择的音频文件列表
    """
    
    def __init__(self, view):
        """
        初始化文件控制器
        
        Args:
            view: 主视图实例
        """
        # 保存视图引用
        self.view = view
        
        # 初始化文件列表
        self.files = []
    
    def select_files(self):
        """
        打开文件选择对话框，让用户选择音频文件
        
        选择的文件会被添加到文件列表中，并更新视图显示
        """
        # 打开文件选择对话框
        file_paths = filedialog.askopenfilenames(
            title="选择音频文件",
            filetypes=[
                ("音频文件", "*.mp3 *.wav *.flac *.m4a"),
                ("所有文件", "*.*")
            ]
        )
        
        # 如果用户选择了文件
        if file_paths:
            # 清空现有文件列表
            self.files = []
            
            # 处理每个选择的文件
            for file_path in file_paths:
                try:
                    # 使用 pathlib 提取文件扩展名（更健壮）
                    format_ext = Path(file_path).suffix[1:].lower()  # 去掉点号
                    
                    # 如果没有扩展名，跳过
                    if not format_ext:
                        messagebox.showwarning("跳过文件", f"无扩展名的文件:\n{file_path}")
                        continue
                    
                    # 创建AudioFile对象
                    audio_file = AudioFile(file_path, format_ext)
                    self.files.append(audio_file)
                except ValueError as e:
                    # 跳过不支持的格式
                    messagebox.showwarning("跳过文件", f"不支持的文件:\n{file_path}\n{e}")
            
            # 更新视图显示文件列表
            if self.view and hasattr(self.view, 'file_list_view'):
                self.view.file_list_view.update_file_list([f.filename for f in self.files])
    
    def get_files(self) -> list[AudioFile]:
        """
        获取当前已选择的文件列表
        
        Returns:
            AudioFile对象列表
        """
        return self.files
    
    def remove_file(self, index):
        """
        移除指定索引的文件
        
        Args:
            index: 要移除文件的索引位置
        """
        # 验证索引有效性
        if 0 <= index < len(self.files):
            # 移除指定索引的文件
            self.files.pop(index)
            
            # 更新视图显示
            if self.view and hasattr(self.view, 'file_list_view'):
                self.view.file_list_view.update_file_list([f.filename for f in self.files])
    
    def clear_files(self):
        """
        清空所有已选择的文件
        """
        # 清空文件列表
        self.files = []
        
        # 更新视图显示空列表
        if self.view and hasattr(self.view, 'file_list_view'):
            self.view.file_list_view.update_file_list([])
