# 五子棋游戏 GitHub 部署脚本 (PowerShell)
# 用于Windows环境的快速部署

Write-Host "🎮 五子棋游戏 - GitHub自动部署脚本" -ForegroundColor Green
Write-Host "=" * 50

# 检查Git是否安装
try {
    $gitVersion = git --version
    Write-Host "✅ Git已安装: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Git未安装，请先安装Git" -ForegroundColor Red
    Write-Host "下载地址: https://git-scm.com/download/win"
    exit 1
}

# 检查是否在正确目录
if (-not (Test-Path "main.py")) {
    Write-Host "❌ 请在项目根目录运行此脚本" -ForegroundColor Red
    exit 1
}

# 初始化Git仓库
if (-not (Test-Path ".git")) {
    Write-Host "初始化Git仓库..." -ForegroundColor Yellow
    git init
    git branch -M main
} else {
    Write-Host "✅ Git仓库已存在" -ForegroundColor Green
}

# 添加文件并提交
Write-Host "添加文件到Git..." -ForegroundColor Yellow
git add .

# 检查是否有变更
$status = git status --porcelain
if ($status) {
    Write-Host "提交变更..." -ForegroundColor Yellow
    git commit -m "Initial commit: 五子棋游戏完整实现"
} else {
    Write-Host "✅ 没有新的变更需要提交" -ForegroundColor Green
}

# GitHub仓库设置指南
Write-Host ""
Write-Host "=" * 50
Write-Host "🚀 GitHub仓库设置指南" -ForegroundColor Cyan
Write-Host "=" * 50
Write-Host ""
Write-Host "请按照以下步骤在GitHub上创建仓库:" -ForegroundColor White
Write-Host "1. 访问 https://github.com/new" -ForegroundColor White
Write-Host "2. 仓库名称建议: gomoku-game 或 five-in-a-row" -ForegroundColor White
Write-Host "3. 设置为公开仓库（Public）" -ForegroundColor White
Write-Host "4. 不要初始化README、.gitignore或LICENSE（我们已经有了）" -ForegroundColor White
Write-Host "5. 点击 'Create repository'" -ForegroundColor White

$repoUrl = Read-Host "`n请输入GitHub仓库URL (例如: https://github.com/username/gomoku-game.git)"

if ($repoUrl) {
    Write-Host "添加远程仓库: $repoUrl" -ForegroundColor Yellow
    git remote add origin $repoUrl
    
    Write-Host "推送代码到GitHub..." -ForegroundColor Yellow
    try {
        git push -u origin main
        Write-Host "✅ 代码成功推送到GitHub!" -ForegroundColor Green
        
        # 询问是否创建发布标签
        $createTag = Read-Host "`n是否创建发布标签？这将触发自动构建 (y/n)"
        
        if ($createTag -eq 'y') {
            $version = Read-Host "请输入版本号 (例如: v1.0.0)"
            if (-not $version.StartsWith('v')) {
                $version = "v$version"
            }
            
            Write-Host "创建标签: $version" -ForegroundColor Yellow
            git tag -a $version -m "Release $version`: 五子棋游戏首个版本"
            git push origin $version
            
            Write-Host "✅ 发布标签已创建，GitHub Actions将自动构建可执行文件" -ForegroundColor Green
        }
        
        Write-Host ""
        Write-Host "=" * 50
        Write-Host "🎉 部署完成!" -ForegroundColor Green
        Write-Host "=" * 50
        Write-Host "📍 仓库地址: $($repoUrl -replace '\.git$', '')" -ForegroundColor Cyan
        Write-Host "📋 后续步骤:" -ForegroundColor White
        Write-Host "1. 访问GitHub仓库查看代码" -ForegroundColor White
        Write-Host "2. 查看Actions页面了解构建状态" -ForegroundColor White
        Write-Host "3. 发布版本后可在Releases页面下载可执行文件" -ForegroundColor White
        Write-Host "4. 可以编辑README.md添加更多说明" -ForegroundColor White
        
        # 尝试打开浏览器
        try {
            Start-Process ($repoUrl -replace '\.git$', '')
        } catch {
            Write-Host "无法自动打开浏览器，请手动访问仓库地址" -ForegroundColor Yellow
        }
        
    } catch {
        Write-Host "❌ 推送失败，请检查仓库URL和权限" -ForegroundColor Red
        Write-Host "错误信息: $_" -ForegroundColor Red
    }
}

Write-Host "`n感谢使用五子棋游戏部署脚本! 🎮" -ForegroundColor Green
Read-Host "按Enter键退出"