@echo off
chcp 65001 >nul
echo 正在启动前端服务...
cd /d "%~dp0前端代码\sjk"
if not exist "node_modules" (
    echo 正在安装依赖...
    call npm install
)
echo 正在启动 Vue 开发服务器...
call npm run serve
pause
