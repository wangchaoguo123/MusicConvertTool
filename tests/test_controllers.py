"""
控制器层测试

测试MainController、FileController、ConversionController和ErrorController的功能
"""
import pytest
import tkinter as tk
from unittest.mock import Mock, patch
from src.controllers.main_controller import MainController
from src.controllers.file_controller import FileController
from src.controllers.conversion_controller import ConversionController
from src.controllers.error_controller import ErrorController


def test_main_controller_creation():
    """
    测试MainController能否正确创建
    
    验证MainController初始化时能正确设置root属性
    """
    root = tk.Tk()
    controller = MainController(root)
    assert controller.root == root
    root.destroy()


def test_file_controller_creation():
    """
    测试FileController能否正确创建
    
    验证FileController初始化时能正确设置view和files属性
    """
    # 创建mock view对象
    mock_view = Mock()
    mock_view.file_list_view = Mock()
    
    controller = FileController(mock_view)
    assert controller.view == mock_view
    assert controller.files == []


def test_conversion_controller_creation():
    """
    测试ConversionController能否正确创建
    
    验证ConversionController初始化时能正确设置main_controller属性
    """
    controller = ConversionController(None)
    assert controller.main_controller is None


def test_error_controller_creation():
    """
    测试ErrorController能否正确创建
    
    验证ErrorController初始化时能正确设置view和errors属性
    """
    controller = ErrorController(None)
    assert controller.view is None
    assert controller.errors == []
