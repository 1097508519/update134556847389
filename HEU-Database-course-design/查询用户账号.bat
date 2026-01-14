@echo off
chcp 65001 >nul
echo ========================================
echo 正在查询数据库中的用户账号...
echo ========================================
echo.

mysql -uroot -p123456 -Dbandnew -e "SELECT user_id AS 'ID', username AS '用户名', password AS '密码', telephone AS '手机号', role AS '角色', band_id AS '乐队ID', fan_id AS '歌迷ID' FROM user;"

if %errorlevel% neq 0 (
    echo.
    echo ========================================
    echo 查询失败！可能的原因：
    echo 1. MySQL 未启动或未安装
    echo 2. 数据库 'bandnew' 不存在
    echo 3. 密码不正确（当前使用: 123456）
    echo.
    echo 请手动在 MySQL 中执行以下 SQL：
    echo SELECT * FROM user;
    echo ========================================
    pause
    exit /b 1
)

echo.
echo ========================================
echo 查询完成！
echo ========================================
pause
