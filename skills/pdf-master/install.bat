@echo off
chcp 65001
cls
echo ==========================================
echo    PDF Master - 安装程序
echo ==========================================
echo.

:: 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python，请先安装Python 3.7+
    pause
    exit /b 1
)

echo [1/4] 正在安装依赖...
pip install pymupdf python-docx pillow -q
if errorlevel 1 (
    echo [错误] 依赖安装失败
    pause
    exit /b 1
)
echo [✓] 依赖安装完成

echo.
echo [2/4] 正在安装Trae技能...
if not exist "%USERPROFILE%\.trae\skills\pdf-master" (
    mkdir "%USERPROFILE%\.trae\skills\pdf-master"
)
copy "skill\SKILL.md" "%USERPROFILE%\.trae\skills\pdf-master\" >nul
echo [✓] Trae技能安装完成

echo.
echo [3/4] 正在创建快捷方式...
echo 脚本位置: %CD%\scripts
echo.

echo [4/4] 安装完成！
echo.
echo ==========================================
echo 使用方法:
echo   1. 重启Trae IDE
echo   2. 在Trae中输入: "帮我处理PDF文件"
echo   3. 或在命令行中使用:
echo      python scripts\pdf_master.py convert "文件.pdf"
echo ==========================================
echo.
pause
