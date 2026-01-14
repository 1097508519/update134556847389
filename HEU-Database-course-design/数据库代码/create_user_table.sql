-- 创建 user 表的修复脚本
-- 如果 bandnew 数据库中缺少 user 表，执行此脚本

USE bandnew;

SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for user
-- ----------------------------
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

-- ----------------------------
-- Records of user
-- ----------------------------
INSERT INTO `user` VALUES (1, 'admin', 'admin123', '13800000000', 'admin', NULL, NULL);
INSERT INTO `user` VALUES (2, 'band1', 'band123', '13811111111', 'band', 1, NULL);
INSERT INTO `user` VALUES (3, 'fan1', 'fan123', '13822222222', 'fan', NULL, 1);

SET FOREIGN_KEY_CHECKS = 1;
