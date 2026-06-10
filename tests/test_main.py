import pytest
from unittest.mock import patch, Mock
from src.main import main


class TestMain:
    
    def test_main_application_creation(self):
        """
        测试主应用程序创建过程
        
        使用mock避免GUI弹出，验证main函数正确初始化各个组件
        """
        # 使用mock避免GUI弹出
        with patch('src.main.tk.Tk') as mock_tk, \
             patch('src.main.MainController') as mock_controller, \
             patch('src.main.DependencyChecker') as mock_checker:
            
            # 设置mock
            mock_tk_instance = Mock()
            mock_tk.return_value = mock_tk_instance
            
            mock_controller_instance = Mock()
            mock_controller.return_value = mock_controller_instance
            
            mock_checker_instance = Mock()
            mock_checker.return_value = mock_checker_instance
            mock_checker_instance.check_all.return_value = []  # 没有缺失依赖
            
            # 调用main函数
            main()
            
            # 验证调用
            mock_tk.assert_called_once()
            mock_controller.assert_called_once_with(mock_tk_instance)
            mock_controller_instance.run.assert_called_once()
