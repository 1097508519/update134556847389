#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
检查和创建 user 表的脚本
如果 bandnew 数据库中缺少 user 表，此脚本会自动创建
"""

import pymysql

# 数据库配置（请根据实际情况修改）
DB_CONFIG = {
    'host': '127.0.0.1',
    'port': 3306,
    'user': 'root',
    'password': '123456',  # 请修改为你的数据库密码
    'database': 'bandnew',
    'charset': 'utf8mb4'
}

def check_and_create_user_table():
    """检查并创建 user 表"""
    try:
        # 连接数据库
        connection = pymysql.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        # 检查 user 表是否存在
        cursor.execute("""
            SELECT COUNT(*) 
            FROM information_schema.TABLES 
            WHERE TABLE_SCHEMA = 'bandnew' 
            AND TABLE_NAME = 'user'
        """)
        
        table_exists = cursor.fetchone()[0] > 0
        
        if table_exists:
            print("✓ user 表已存在")
            
            # 检查是否有数据
            cursor.execute("SELECT COUNT(*) FROM `user`")
            count = cursor.fetchone()[0]
            print(f"✓ user 表中有 {count} 条记录")
            
            if count == 0:
                print("警告: user 表中没有数据，正在插入测试数据...")
                insert_default_users(cursor, connection)
        else:
            print("× user 表不存在，正在创建...")
            create_user_table(cursor, connection)
            insert_default_users(cursor, connection)
            print("✓ user 表创建成功！")
        
        # 显示所有用户
        cursor.execute("SELECT user_id, username, role, band_id, fan_id FROM `user`")
        users = cursor.fetchall()
        print("\n当前数据库中的用户:")
        print("-" * 60)
        print(f"{'ID':<5} {'用户名':<15} {'角色':<10} {'乐队ID':<10} {'歌迷ID':<10}")
        print("-" * 60)
        for user in users:
            print(f"{user[0]:<5} {user[1]:<15} {user[2]:<10} {str(user[3] if user[3] else ''):<10} {str(user[4] if user[4] else ''):<10}")
        print("-" * 60)
        
        cursor.close()
        connection.close()
        print("\n✓ 操作完成！")
        
    except pymysql.Error as e:
        print(f"× 数据库错误: {e}")
        print("\n请检查:")
        print("1. MySQL 服务是否正常运行")
        print("2. 数据库 'bandnew' 是否存在")
        print("3. 数据库用户名和密码是否正确")
        print("4. 如果数据库不存在，请先执行: mysql -uroot -p123456 < 数据库代码/bandnew.sql")
    except Exception as e:
        print(f"× 发生错误: {e}")

def create_user_table(cursor, connection):
    """创建 user 表"""
    sql = """
    SET FOREIGN_KEY_CHECKS = 0;
    
    DROP TABLE IF EXISTS `user`;
    CREATE TABLE `user`  (
      `user_id` int(11) NOT NULL AUTO_INCREMENT COMMENT '用户id',
      `username` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '用户名',
      `password` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '密码',
      `telephone` varchar(20) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '手机号',
      `role` enum('admin','band','fan') CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL DEFAULT 'fan' COMMENT '用户角色',
      `band_id` int(20) NULL DEFAULT NULL COMMENT '关联乐队id',
      `fan_id` int(11) NULL DEFAULT NULL COMMENT '关联歌迷id',
      PRIMARY KEY (`user_id`) USING BTREE,
      UNIQUE INDEX `username`(`username` ASC) USING BTREE,
      UNIQUE INDEX `telephone`(`telephone` ASC) USING BTREE,
      INDEX `band_id`(`band_id` ASC) USING BTREE,
      INDEX `fan_id`(`fan_id` ASC) USING BTREE,
      CONSTRAINT `user_ibfk_1` FOREIGN KEY (`band_id`) REFERENCES `band` (`band_id`) ON DELETE SET NULL ON UPDATE CASCADE,
      CONSTRAINT `user_ibfk_2` FOREIGN KEY (`fan_id`) REFERENCES `fan` (`fan_id`) ON DELETE SET NULL ON UPDATE CASCADE
    ) ENGINE = InnoDB AUTO_INCREMENT = 1001 CHARACTER SET = utf8 COLLATE = utf8_general_ci ROW_FORMAT = DYNAMIC;
    
    SET FOREIGN_KEY_CHECKS = 1;
    """
    
    # 执行多个语句
    for statement in sql.split(';'):
        statement = statement.strip()
        if statement:
            cursor.execute(statement)
    connection.commit()

def insert_default_users(cursor, connection):
    """插入默认用户数据"""
    users = [
        (1, 'admin', 'admin123', '13800000000', 'admin', None, None),
        (2, 'band1', 'band123', '13811111111', 'band', 1, None),
        (3, 'fan1', 'fan123', '13822222222', 'fan', None, 1)
    ]
    
    for user in users:
        try:
            cursor.execute("""
                INSERT INTO `user` (user_id, username, password, telephone, role, band_id, fan_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                username = VALUES(username),
                password = VALUES(password),
                telephone = VALUES(telephone),
                role = VALUES(role),
                band_id = VALUES(band_id),
                fan_id = VALUES(fan_id)
            """, user)
        except pymysql.Error as e:
            print(f"  警告: 插入用户 {user[1]} 时出错: {e}")
    
    connection.commit()
    print("✓ 默认用户数据已插入")

if __name__ == '__main__':
    print("=" * 60)
    print("检查和创建 user 表脚本")
    print("=" * 60)
    print()
    check_and_create_user_table()
