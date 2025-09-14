# 🚀 五子棋游戏部署指南

本指南将帮助你将五子棋游戏快速部署到GitHub，并设置自动化构建和发布。

## 📋 部署前准备

### 必需工具
- ✅ **Git** - 版本控制工具
- ✅ **GitHub账号** - 用于托管代码
- ✅ **Python 3.6+** - 运行环境

### 检查清单
- [ ] 游戏已在本地测试运行正常
- [ ] 已安装Git并配置用户信息
- [ ] 已登录GitHub账号

## 🎯 快速部署（推荐）

### 方法一：使用PowerShell脚本（Windows）
```powershell
# 在项目根目录运行
.\deploy.ps1
```

### 方法二：使用Python脚本（跨平台）
```bash
# 在项目根目录运行
python deploy.py
```

## 📝 手动部署步骤

如果自动脚本无法使用，可以按以下步骤手动部署：

### 1. 初始化Git仓库
```bash
git init
git branch -M main
git add .
git commit -m "Initial commit: 五子棋游戏完整实现"
```

### 2. 在GitHub创建仓库
1. 访问 [GitHub新建仓库页面](https://github.com/new)
2. 仓库名称：`gomoku-game`（或其他名称）
3. 设置为**公开仓库**
4. **不要**勾选初始化文件选项
5. 点击"Create repository"

### 3. 连接远程仓库
```bash
# 替换为你的实际仓库URL
git remote add origin https://github.com/YOUR_USERNAME/gomoku-game.git
git push -u origin main
```

### 4. 创建发布标签（可选）
```bash
# 创建版本标签，触发自动构建
git tag -a v1.0.0 -m "Release v1.0.0: 五子棋游戏首个版本"
git push origin v1.0.0
```

## 🔧 自动化功能说明

### GitHub Actions工作流
项目包含完整的CI/CD配置（`.github/workflows/build-and-release.yml`），提供：

- **自动测试** - 多Python版本兼容性测试
- **跨平台构建** - Windows、macOS、Linux可执行文件
- **自动发布** - 标签推送时自动创建Release

### 构建产物
每次发布将自动生成：
- `Gomoku-windows-latest.exe` - Windows可执行文件
- `Gomoku-macos-latest` - macOS可执行文件  
- `Gomoku-ubuntu-latest` - Linux可执行文件

## 📦 发布新版本

### 创建新版本
```bash
# 1. 更新代码并提交
git add .
git commit -m "feat: 添加新功能"
git push

# 2. 创建新版本标签
git tag -a v1.1.0 -m "Release v1.1.0: 新功能更新"
git push origin v1.1.0
```

### 版本号规范
建议使用[语义化版本](https://semver.org/lang/zh-CN/)：
- `v1.0.0` - 主版本.次版本.修订版本
- `v1.0.1` - 修复bug
- `v1.1.0` - 新增功能
- `v2.0.0` - 重大更新

## 🌐 访问和分享

### 仓库地址
- **代码仓库**: `https://github.com/YOUR_USERNAME/gomoku-game`
- **发布页面**: `https://github.com/YOUR_USERNAME/gomoku-game/releases`
- **Actions状态**: `https://github.com/YOUR_USERNAME/gomoku-game/actions`

### 分享游戏
用户可以通过以下方式获取游戏：
1. **下载可执行文件** - 从Releases页面下载对应平台版本
2. **克隆源码运行** - `git clone` + `python main.py`
3. **在线查看代码** - 直接在GitHub浏览

## 🔍 故障排除

### 常见问题

**Q: 推送代码时提示权限错误**
A: 检查GitHub用户名和邮箱配置，或使用Personal Access Token

**Q: Actions构建失败**
A: 查看Actions页面的详细日志，通常是依赖或语法问题

**Q: 可执行文件无法运行**
A: 确保下载了正确平台的版本，Windows可能需要安装VC++运行库

### 获取帮助
- 查看项目[README.md](README.md)
- 提交[GitHub Issue](https://github.com/YOUR_USERNAME/gomoku-game/issues)
- 查看[GitHub Actions文档](https://docs.github.com/en/actions)

## 🎉 部署完成

恭喜！你的五子棋游戏现在已经：
- ✅ 托管在GitHub上
- ✅ 具备自动化构建能力
- ✅ 可以轻松分享给其他人
- ✅ 支持版本管理和更新

享受你的游戏开发成果吧！🎮