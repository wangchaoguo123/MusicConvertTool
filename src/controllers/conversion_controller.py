"""
转换控制器模块

负责处理音频格式转换的业务逻辑
"""
from tkinter import messagebox
from src.models.conversion_params import ConversionParams
from src.utils.conversion_engine import ConversionEngine
from src.utils.progress_manager import ProgressManager


class ConversionController:
    """
    转换控制器类，负责音频格式转换的控制流程
    
    协调文件控制器、转换引擎和进度管理器完成转换任务
    
    属性:
        main_controller: 主控制器实例
        view: 主视图实例
        file_controller: 文件控制器实例
        conversion_engine: 转换引擎实例
        progress_manager: 进度管理器实例
        _is_converting: 转换状态标志（私有）
    """
    
    def __init__(self, main_controller):
        """
        初始化转换控制器
        
        Args:
            main_controller: 主控制器实例，用于访问其他控制器和视图
        """
        # 保存主控制器引用
        self.main_controller = main_controller
        
        # 从主控制器获取视图和文件控制器
        if main_controller:
            self.view = main_controller.view
            self.file_controller = main_controller.file_controller
        else:
            self.view = None
            self.file_controller = None
        
        # 创建转换引擎和进度管理器
        self.conversion_engine = ConversionEngine()
        self.progress_manager = ProgressManager(self.view)
        
        # 初始化转换状态
        self._is_converting = False
    
    def start_conversion(self):
        """
        开始音频格式转换
        
        获取文件列表和转换参数，执行批量转换
        """
        # 如果正在转换中，忽略重复调用
        if self._is_converting:
            return
        
        # 获取文件列表
        if not self.file_controller:
            return
        
        files = self.file_controller.get_files()
        if not files:
            return
        
        # 获取转换参数
        if not self.view or not hasattr(self.view, 'parameter_view'):
            return
        
        # 从参数视图获取参数字典
        params_dict = self.view.parameter_view.get_parameters()
        
        try:
            # 创建转换参数对象
            params = ConversionParams(**params_dict)
        except ValueError as e:
            # 参数错误处理 - 使用 GUI 显示错误
            messagebox.showerror("参数错误", str(e))
            return
        
        # 设置转换状态
        self._is_converting = True
        
        # 禁用转换按钮
        if self.view and hasattr(self.view, 'button_frame'):
            self.view.button_frame.convert_button.config(state='disabled')
        
        # 执行转换
        try:
            results = self.conversion_engine.convert_batch(
                files, params, 
                file_progress_callback=self.progress_manager.update_file_progress,
                batch_progress_callback=self.progress_manager.update_batch_progress
            )
            
            # 显示结果
            self._show_results(results)
        except Exception as e:
            # 错误处理 - 使用 GUI 显示错误
            messagebox.showerror("转换错误", f"转换过程中发生错误:\n{e}")
        finally:
            # 重置转换状态
            self._is_converting = False
            
            # 启用转换按钮
            if self.view and hasattr(self.view, 'button_frame'):
                self.view.button_frame.convert_button.config(state='normal')
            
            # 重置进度
            self.progress_manager.reset()
    
    def _show_results(self, results):
        """
        显示转换结果
        
        Args:
            results: 转换结果列表
        """
        # 统计成功和失败的数量
        success_count = sum(1 for r in results if r.get('success', False))
        fail_count = len(results) - success_count
        
        # 显示结果信息 - 使用 GUI 显示
        if fail_count == 0:
            messagebox.showinfo("转换完成", f"{success_count} 个文件全部转换成功")
        else:
            messagebox.showwarning("转换完成", f"{success_count} 个成功, {fail_count} 个失败")
