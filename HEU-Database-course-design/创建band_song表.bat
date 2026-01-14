@echo off
chcp 65001 >nul
echo 正在创建 band_song 表...
mysql -uroot -p123456 bandnew < "数据库代码\create_band_song_table.sql"
if %errorlevel% == 0 (
    echo band_song 表创建成功！
) else (
    echo 创建失败，请检查 MySQL 是否正常运行，数据库 bandnew 是否存在
)
pause
