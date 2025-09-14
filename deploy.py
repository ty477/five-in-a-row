#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHub自动部署脚本
用于快速将五子棋游戏部署到GitHub并设置自动化构建
"""

import os
import subprocess
import sys
from pathlib import Path

def run_command(command, check=True):
    """执行命令并返回结果"""
    print(f"执行命令: {command}")
    try:
        result = subprocess.run(command, shell=True, check=check, 
                              capture_output=True, text=True)
        if result.stdout:
            print(result.stdout)
        return result
    except subprocess.CalledProcessError as e:
        print(f"命令执行失败: {e}")
        if e.stderr:
            print(f"错误信息: {e.stderr}")
        return None

def check_git():
    """检查Git是否安装"""
    result = run_command("git --version", check=False)
    if result and result.returncode == 0:
        print("✅ Git已安装")
        return True
    else:
        print("❌ Git未安装，请先安装Git")
        return False

def init_git_repo():
    """初始化Git仓库"""
    if not os.path.exists(".git"):
        print("初始化Git仓库...")
        run_command("git init")
        run_command("git branch -M main")
    else:
        print("✅ Git仓库已存在")

def create_gitignore():
    """确保.gitignore文件存在"""
    if not os.path.exists(".gitignore"):
        print("创建.gitignore文件...")
        # .gitignore内容已经在之前创建
    else:
        print("✅ .gitignore文件已存在")

def add_and_commit():
    """添加文件并提交"""
    print("添加文件到Git...")
    run_command("git add .")
    
    # 检查是否有变更
    result = run_command("git status --porcelain", check=False)
    if result and result.stdout.strip():
        print("提交变更...")
        run_command('git commit -m "Initial commit: 五子棋游戏完整实现"')
    else:
        print("✅ 没有新的变更需要提交")

def setup_github_repo():
    """设置GitHub仓库"""
    print("\n" + "="*50)
    print("🚀 GitHub仓库设置指南")
    print("="*50)
    
    print("\n请按照以下步骤在GitHub上创建仓库：")
    print("1. 访问 https://github.com/new")
    print("2. 仓库名称建议: gomoku-game 或 five-in-a-row")
    print("3. 设置为公开仓库（Public）")
    print("4. 不要初始化README、.gitignore或LICENSE（我们已经有了）")
    print("5. 点击 'Create repository'")
    
    repo_url = input("\n请输入GitHub仓库URL (例如: https://github.com/username/gomoku-game.git): ")
    
    if repo_url:
        print(f"添加远程仓库: {repo_url}")
        run_command(f"git remote add origin {repo_url}")
        
        print("推送代码到GitHub...")
        result = run_command("git push -u origin main", check=False)
        
        if result and result.returncode == 0:
            print("✅ 代码成功推送到GitHub!")
            return repo_url
        else:
            print("❌ 推送失败，请检查仓库URL和权限")
            return None
    
    return None

def create_release():
    """创建发布版本"""
    print("\n" + "="*50)
    print("📦 创建发布版本")
    print("="*50)
    
    create_tag = input("是否创建发布标签？这将触发自动构建 (y/n): ").lower()
    
    if create_tag == 'y':
        version = input("请输入版本号 (例如: v1.0.0): ")
        if not version.startswith('v'):
            version = 'v' + version
            
        print(f"创建标签: {version}")
        run_command(f'git tag -a {version} -m "Release {version}: 五子棋游戏首个版本"')
        run_command(f"git push origin {version}")
        
        print("✅ 发布标签已创建，GitHub Actions将自动构建可执行文件")

def main():
    """主函数"""
    print("🎮 五子棋游戏 - GitHub自动部署脚本")
    print("="*50)
    
    # 检查当前目录
    if not os.path.exists("main.py"):
        print("❌ 请在项目根目录运行此脚本")
        sys.exit(1)
    
    # 检查Git
    if not check_git():
        sys.exit(1)
    
    # 初始化Git仓库
    init_git_repo()
    
    # 创建.gitignore
    create_gitignore()
    
    # 添加和提交文件
    add_and_commit()
    
    # 设置GitHub仓库
    repo_url = setup_github_repo()
    
    if repo_url:
        # 创建发布版本
        create_release()
        
        print("\n" + "="*50)
        print("🎉 部署完成!")
        print("="*50)
        print(f"📍 仓库地址: {repo_url.replace('.git', '')}")
        print("📋 后续步骤:")
        print("1. 访问GitHub仓库查看代码")
        print("2. 查看Actions页面了解构建状态")
        print("3. 发布版本后可在Releases页面下载可执行文件")
        print("4. 可以编辑README.md添加更多说明")
        
        # 打开浏览器
        try:
            import webbrowser
            webbrowser.open(repo_url.replace('.git', ''))
        except:
            pass
    
    print("\n感谢使用五子棋游戏部署脚本! 🎮")

if __name__ == "__main__":
    main()