#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
五子棋游戏主程序
作者: CodeBuddy
版本: 1.0.0
"""

import sys
import os
import tkinter as tk
from tkinter import messagebox

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from gui.main_window import MainWindow
    from utils.constants import *
except ImportError as e:
    print(f"导入模块失败: {e}")
    print("请确保所有必要的文件都存在")
    sys.exit(1)

def main():
    """主函数"""
    try:
        # 创建并运行游戏
        print("正在启动五子棋游戏...")
        game = MainWindow()
        print("游戏界面已创建，开始运行...")
        game.run()
        
    except Exception as e:
        error_msg = f"游戏运行出错: {str(e)}"
        print(error_msg)
        
        # 尝试显示错误对话框
        try:
            root = tk.Tk()
            root.withdraw()  # 隐藏主窗口
            messagebox.showerror("错误", error_msg)
            root.destroy()
        except:
            pass  # 如果连对话框都无法显示，就静默退出
            
        sys.exit(1)

if __name__ == "__main__":
    print("=" * 50)
    print("🎮 五子棋游戏 v1.0.0")
    print("=" * 50)
    print("功能特性:")
    print("✓ 人机对战模式")
    print("✓ 人人对战模式") 
    print("✓ 三种AI难度等级")
    print("✓ 悔棋功能")
    print("✓ 游戏统计")
    print("✓ 直观的图形界面")
    print("=" * 50)
    
    main()