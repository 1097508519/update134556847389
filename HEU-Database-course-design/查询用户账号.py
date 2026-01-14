#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
查询数据库中的用户账号信息
"""
import sys
import os
import pymysql

# 添加后端代码目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '后端代码'))

try:
    from config import BaseConfig
    DB_CONFIG = {
        'host': BaseConfig.HOST,
        'port': int(BaseConfig.PORT),
        'user': BaseConfig.USERNAME,
        'password': BaseConfig.PASSWORD,
        'database': BaseConfig.DBNAME,
        'charset': 'utf8mb4'
    }
    print("✅ 已读取配置文件")
except ImportError:
    # 如果导入失败，使用默认配置
    print("⚠️  无法导入配置文件，使用默认配置...")
    DB_CONFIG = {
        'host': '127.0.0.1',
        'port': 3306,
        'user': 'root',
        'password': '123456',
        'database': 'bandnew',
        'charset': 'utf8mb4'
    }

try:
    # 连接数据库
    print(f"正在连接数据库: {DB_CONFIG['database']} @ {DB_CONFIG['host']}:{DB_CONFIG['port']}")
    connection = pymysql.connect(**DB_CONFIG)
    
    print("=" * 60)
    print("数据库连接成功！正在查询用户数据...")
    print("=" * 60)
    
    with connection.cursor() as cursor:
        # 查询所有用户
        sql = "SELECT user_id, username, password, telephone, role, band_id, fan_id FROM user"
        cursor.execute(sql)
        results = cursor.fetchall()
        
        if not results:
            print("\n❌ 数据库中没有找到任何用户数据！")
            print("\n请先执行以下SQL文件导入初始数据：")
            print("  - 数据库代码/bandnew.sql")
        else:
            print(f"\n✅ 找到 {len(results)} 个用户账号：\n")
            print("-" * 60)
            print(f"{'序号':<6}{'用户名':<15}{'密码':<15}{'手机号':<15}{'角色':<10}{'乐队ID':<10}{'歌迷ID':<10}")
            print("-" * 60)
            
            for row in results:
                user_id, username, password, telephone, role, band_id, fan_id = row
                telephone = telephone or "-"
                band_id = str(band_id) if band_id else "-"
                fan_id = str(fan_id) if fan_id else "-"
                role_name = {'admin': '管理员', 'band': '乐队', 'fan': '歌迷'}.get(role, role)
                
                print(f"{user_id:<6}{username:<15}{password:<15}{telephone:<15}{role_name:<10}{band_id:<10}{fan_id:<10}")
            
            print("-" * 60)
            print("\n📋 可用的登录账号：")
            print("=" * 60)
            for row in results:
                user_id, username, password, telephone, role, band_id, fan_id = row
                role_name = {'admin': '管理员', 'band': '乐队用户', 'fan': '歌迷用户'}.get(role, role)
                print(f"\n【{role_name}】")
                print(f"  用户名: {username}")
                print(f"  密码:   {password}")
                if telephone:
                    print(f"  手机号: {telephone}")
                if role == 'band' and band_id:
                    print(f"  关联乐队ID: {band_id}")
                if role == 'fan' and fan_id:
                    print(f"  关联歌迷ID: {fan_id}")
    
    connection.close()
    print("\n" + "=" * 60)
    print("查询完成！")
    print("=" * 60)
    
except pymysql.Error as e:
    print(f"\n❌ 数据库连接失败：{e}")
    print("\n请检查：")
    print("1. MySQL服务是否已启动")
    print("2. 数据库 'bandnew' 是否存在")
    print("3. config.py 中的数据库配置是否正确")
    print("   - 主机: 127.0.0.1")
    print("   - 端口: 3306")
    print("   - 用户名: root")
    print("   - 密码: 123456")
    print("   - 数据库名: bandnew")
    
except Exception as e:
    print(f"\n❌ 发生错误：{e}")
    import traceback
    traceback.print_exc()
