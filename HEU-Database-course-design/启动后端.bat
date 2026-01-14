@echo off
chcp 65001 >nul
echo 正在启动后端服务...
cd /d %~dp0后端代码
if exist venv\Scripts\activate.bat (
    echo 激活虚拟环境...
    call venv\Scripts\activate.bat
)
echo 启动 Flask 应用...
python app.py
pause
