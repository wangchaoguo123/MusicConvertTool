import tkinter as tk
from tkinter import ttk


class FileListView:
    """
    文件列表视图类，负责显示和管理音频文件列表
    
    属性:
        frame: 主框架实例
        file_listbox: 文件列表组件
    """
    
    def __init__(self, parent):
        """
        初始化文件列表视图
        
        Args:
            parent: 父容器组件
        """
        self.frame = parent
        self.frame.pack(fill=tk.BOTH, expand=True)
        
        self._create_widgets()
    
    def _create_widgets(self):
        """
        创建文件列表视图的所有GUI组件
        """
        # 文件列表，显示选中的音频文件
        self.file_listbox = tk.Listbox(self.frame, height=6)
        self.file_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # 滚动条，支持长列表滚动
        scrollbar = ttk.Scrollbar(self.frame, orient=tk.VERTICAL, command=self.file_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.file_listbox.configure(yscrollcommand=scrollbar.set)
    
    def update_file_list(self, files):
        """
        更新文件列表显示
        
        Args:
            files: 要显示的文件路径列表
        """
        self.file_listbox.delete(0, tk.END)
        for file in files:
            self.file_listbox.insert(tk.END, file)
    
    def get_selected_files(self):
        """
        获取用户选中的文件列表
        
        Returns:
            选中文件的路径列表
        """
        return [self.file_listbox.get(i) for i in self.file_listbox.curselection()]