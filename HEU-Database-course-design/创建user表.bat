@echo off
chcp 65001 >nul
echo 正在创建 user 表...
mysql -uroot -p123456 bandnew < "数据库代码\create_user_table.sql"
if %errorlevel% == 0 (
    echo user 表创建成功！
    echo.
    echo 可用的登录账号：
    echo - 管理员: admin / admin123
    echo - 乐队用户: band1 / band123
    echo - 歌迷用户: fan1 / fan123
) else (
    echo 创建失败，请检查 MySQL 是否正常运行，数据库 bandnew 是否存在
    echo 如果数据库不存在，请先执行: mysql -uroot -p123456 ^< "数据库代码\bandnew.sql"
)
pause
