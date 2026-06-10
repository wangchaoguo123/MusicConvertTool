"""
主应用程序模块

提供应用程序的入口点，负责初始化和启动GUI应用
"""
import sys
import os

# 添加项目根目录到Python路径，支持直接运行 python src/main.py
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tkinter as tk
from src.controllers.main_controller import MainController
from src.utils.dependency_checker import DependencyChecker


def main():
    """
    应用程序主入口函数
    
    执行以下步骤：
    1. 检查系统依赖
    2. 如果依赖缺失，显示错误信息并退出
    3. 创建主窗口和控制器
    4. 启动应用程序主循环
    """
    # 检查依赖
    checker = DependencyChecker()
    missing = checker.check_all()
    
    # 如果有缺失依赖，显示错误信息
    if missing:
        print("缺少以下依赖:")
        for dep in missing:
            print(f"  - {dep}")
        print("\n安装说明:")
        instructions = checker.get_installation_instructions()
        for instruction in instructions:
            print(f"  {instruction}")
        return
    
    # 创建主窗口
    root = tk.Tk()
    app = MainController(root)
    app.run()


if __name__ == "__main__":
    main()