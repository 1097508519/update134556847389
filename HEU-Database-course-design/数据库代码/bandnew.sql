/*
 Navicat Premium Data Transfer

 Source Server         : MySQL
 Source Server Type    : MySQL
 Source Server Version : 80011
 Source Host           : localhost:3306
 Source Schema         : bandnew

 Target Server Type    : MySQL
 Target Server Version : 80011
 File Encoding         : 65001

 Date: 10/01/2026 16:01:14
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for album
-- ----------------------------
DROP TABLE IF EXISTS `album`;
CREATE TABLE `album`  (
  `album_id` int(11) NOT NULL AUTO_INCREMENT COMMENT '专辑id',
  `album_name` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '专辑名称',
  `publish_date` date NULL DEFAULT NULL COMMENT '发表时间',
  `album_intro` text CHARACTER SET utf8 COLLATE utf8_general_ci NULL COMMENT '专辑文案',
  `band_id` int(20) NULL DEFAULT NULL COMMENT '乐队id',
  `avg_score` decimal(4, 2) UNSIGNED ZEROFILL NOT NULL COMMENT '专辑平均评分',
  PRIMARY KEY (`album_id`) USING BTREE,
  INDEX `band_id`(`band_id` ASC) USING BTREE,
  CONSTRAINT `album_ibfk_1` FOREIGN KEY (`band_id`) REFERENCES `band` (`band_id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 51 CHARACTER SET = utf8 COLLATE = utf8_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of album
-- ----------------------------
INSERT INTO `album` VALUES (1, 'Shi Rui', '2023-05-19', 'To clear or reload various internal caches, flush tables, or acquire locks, control-click           ', 3, 03.00);
INSERT INTO `album` VALUES (2, 'Duan Zitao', '2020-08-29', 'Success consists of going from failure to failure without loss of enthusiasm.', 3, 05.00);
INSERT INTO `album` VALUES (3, 'April Garcia', '2025-06-07', 'I will greet this day with love in my heart. I destroy my enemies when I make them my friends.', 1, 02.00);
INSERT INTO `album` VALUES (4, 'Lau Ka Man', '2012-08-15', 'All journeys have secret destinations of which the traveler is unaware.                             ', 1, 00.00);
INSERT INTO `album` VALUES (5, 'Kwan Chieh Lun', '2000-06-30', 'All journeys have secret destinations of which the traveler is unaware.                             ', 5, 06.00);
INSERT INTO `album` VALUES (6, 'Wu Ka Fai', '2016-04-01', 'Flexible settings enable you to set up a custom key for comparison and synchronization.', 3, 06.00);
INSERT INTO `album` VALUES (7, 'Ying Tin Lok', '2024-06-15', 'To connect to a database or schema, simply double-click it in the pane.                             ', 2, 00.00);
INSERT INTO `album` VALUES (8, 'Ye Yunxi', '2001-08-31', 'Navicat provides a wide range advanced features, such as compelling code editing                    ', 1, 02.50);
INSERT INTO `album` VALUES (9, 'Eugene Mills', '2016-12-31', 'To successfully establish a new connection to local/remote server - no matter via                   ', 4, 03.50);
INSERT INTO `album` VALUES (10, 'Xiong Zhennan', '2008-11-20', 'Optimism is the one quality more associated with success and happiness than any other.', 1, 05.00);
INSERT INTO `album` VALUES (11, 'Tang Lan', '2000-12-04', 'Import Wizard allows you to import data to tables/collections from CSV, TXT, XML, DBF and more.', 3, 04.50);
INSERT INTO `album` VALUES (12, 'Yan Xiaoming', '2025-03-27', 'To start working with your server in Navicat, you should first establish a connection               ', 1, 07.00);

-- ----------------------------
-- Table structure for album_review
-- ----------------------------
DROP TABLE IF EXISTS `album_review`;
CREATE TABLE `album_review`  (
  `review_id` int(11) NOT NULL AUTO_INCREMENT COMMENT '乐评id',
  `fan_id` int(11) NOT NULL COMMENT '粉丝id',
  `album_id` int(11) NOT NULL COMMENT '专辑id',
  `review_content` text CHARACTER SET utf8 COLLATE utf8_general_ci NULL COMMENT '乐评内容',
  `score` int(11) NULL DEFAULT NULL COMMENT '分数(1-10)',
  `review_time` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`review_id`) USING BTREE,
  UNIQUE INDEX `fan_id`(`fan_id` ASC, `album_id` ASC) USING BTREE,
  INDEX `album_id`(`album_id` ASC) USING BTREE,
  CONSTRAINT `album_review_ibfk_1` FOREIGN KEY (`fan_id`) REFERENCES `fan` (`fan_id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `album_review_ibfk_2` FOREIGN KEY (`album_id`) REFERENCES `album` (`album_id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 105 CHARACTER SET = utf8 COLLATE = utf8_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of album_review
-- ----------------------------
INSERT INTO `album_review` VALUES (1, 8, 8, 'It provides strong authentication and secure encrypted communications between two                   ', 4, '2009-02-03 01:14:47');
INSERT INTO `album_review` VALUES (2, 7, 10, 'Typically, it is employed as an encrypted version of Telnet.', 1, '2025-03-12 06:37:42');
INSERT INTO `album_review` VALUES (3, 6, 9, 'Such sessions are also susceptible to session hijacking, where a malicious user takes               ', 2, '2013-05-01 14:35:29');
INSERT INTO `album_review` VALUES (4, 12, 2, 'SSH serves to prevent such vulnerabilities and allows you to access a remote server\'s               ', 5, '2008-04-15 17:38:44');
INSERT INTO `album_review` VALUES (5, 9, 6, 'Navicat Cloud provides a cloud service for synchronizing connections, queries, model                ', 6, '2003-12-26 13:31:50');
INSERT INTO `album_review` VALUES (6, 15, 5, 'After logged in the Navicat Cloud feature, the Navigation pane will be divided into                 ', 6, '2018-11-11 18:50:40');
INSERT INTO `album_review` VALUES (7, 1, 8, 'Remember that failure is an event, not a person.', 1, '2018-03-25 09:20:28');
INSERT INTO `album_review` VALUES (8, 13, 9, 'Navicat 15 has added support for the system-wide dark mode.', 5, '2019-10-23 00:28:54');
INSERT INTO `album_review` VALUES (9, 3, 3, 'There is no way to happiness. Happiness is the way.', 2, '2022-04-16 01:13:38');
INSERT INTO `album_review` VALUES (10, 5, 1, 'If the plan doesn’t work, change the plan, but never the goal.', 5, '2019-08-09 04:14:34');
INSERT INTO `album_review` VALUES (11, 17, 12, 'If the plan doesn’t work, change the plan, but never the goal. If it scares you,                  ', 7, '2011-10-09 03:22:03');
INSERT INTO `album_review` VALUES (12, 20, 11, 'You cannot save people, you can just love them.', 3, '2013-03-18 02:04:33');
INSERT INTO `album_review` VALUES (13, 16, 1, 'The Information Pane shows the detailed object information, project activities, the                 ', 1, '2015-03-01 04:45:05');
INSERT INTO `album_review` VALUES (14, 19, 10, 'Sometimes you win, sometimes you learn. Navicat Monitor is a safe, simple and agentless             ', 9, '2015-05-17 08:10:38');
INSERT INTO `album_review` VALUES (15, 2, 11, 'Navicat Monitor can be installed on any local computer or virtual machine and does                  ', 6, '2006-06-15 16:31:04');

-- ----------------------------
-- Table structure for band
-- ----------------------------
DROP TABLE IF EXISTS `band`;
CREATE TABLE `band`  (
  `band_id` int(20) NOT NULL AUTO_INCREMENT COMMENT '乐队id',
  `band_name` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '乐队名',
  `establish_data` date NULL DEFAULT NULL COMMENT '成立时间',
  `band_intro` text CHARACTER SET utf8 COLLATE utf8_general_ci NULL COMMENT '乐队介绍',
  `captain_id` int(11) NOT NULL COMMENT '队长id',
  `member_count` int(10) UNSIGNED ZEROFILL NULL DEFAULT NULL,
  PRIMARY KEY (`band_id`) USING BTREE,
  UNIQUE INDEX `band_name`(`band_name` ASC, `band_id` ASC) USING BTREE,
  UNIQUE INDEX `captain_id`(`captain_id` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1001 CHARACTER SET = utf8 COLLATE = utf8_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of band
-- ----------------------------
INSERT INTO `band` VALUES (1, 'Brandon Moore', '2005-02-24', 'The Main Window consists of several toolbars and panes for you to work on connections,              ', 1, 0000000003);
INSERT INTO `band` VALUES (2, 'Ray Wood', '2007-11-30', 'There is no way to happiness. Happiness is the way. After comparing data, the window                ', 3, 0000000001);
INSERT INTO `band` VALUES (3, 'Morita Daichi', '2007-04-19', 'Navicat Monitor is a safe, simple and agentless remote server monitoring tool that                  ', 7, 0000000003);
INSERT INTO `band` VALUES (4, 'Wong Wai Man', '2000-08-24', 'The Navigation pane employs tree structure which allows you to take action upon the                 ', 9, 0000000003);
INSERT INTO `band` VALUES (5, 'Nicole Hernandez', '2003-08-12', 'Navicat provides a wide range advanced features, such as compelling code editing                    ', 2, 0000000001);

-- ----------------------------
-- Table structure for band_member
-- ----------------------------
DROP TABLE IF EXISTS `band_member`;
CREATE TABLE `band_member`  (
  `member_id` int(11) NOT NULL AUTO_INCREMENT COMMENT '成员id',
  `member_name` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '成员名',
  `gender` enum('男','女') CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '性别',
  `age` int(11) NULL DEFAULT NULL COMMENT '年龄',
  `role` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '乐队角色',
  `join_date` datetime NOT NULL COMMENT '加入时间',
  `leave_date` datetime NULL DEFAULT NULL COMMENT '离开时间',
  `band_id` int(20) NULL DEFAULT NULL COMMENT '乐队id',
  PRIMARY KEY (`member_id`) USING BTREE,
  INDEX `band_id`(`band_id` ASC) USING BTREE,
  CONSTRAINT `band_member_ibfk_1` FOREIGN KEY (`band_id`) REFERENCES `band` (`band_id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 11 CHARACTER SET = utf8 COLLATE = utf8_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of band_member
-- ----------------------------
INSERT INTO `band_member` VALUES (1, 'Ma Lai Yan', '女', 29, '吉他手', '2006-05-28 18:26:58', '2009-02-28 22:25:22', 3);
INSERT INTO `band_member` VALUES (2, 'Sheh Siu Wai', '女', 25, '主唱', '2006-08-13 17:37:29', '2019-09-07 04:55:33', 2);
INSERT INTO `band_member` VALUES (3, 'Peggy Fernandez', '女', 25, '吉他手', '2002-12-20 20:43:39', '2002-02-24 03:33:36', 4);
INSERT INTO `band_member` VALUES (4, 'Henry Hicks', '女', 33, '鼓手', '2000-07-18 23:07:06', '2017-04-17 01:46:37', 4);
INSERT INTO `band_member` VALUES (5, 'Hou Rui', '男', 37, '主唱', '2001-11-07 20:25:35', '2007-08-28 10:44:27', 4);
INSERT INTO `band_member` VALUES (6, 'Long Ziyi', '女', 25, '键盘手', '2002-04-03 15:33:53', '2023-07-28 22:49:27', 3);
INSERT INTO `band_member` VALUES (7, 'Murakami Ayato', '女', 27, '鼓手', '2001-09-15 00:54:34', '2021-11-25 03:48:17', 1);
INSERT INTO `band_member` VALUES (8, 'Xue Yunxi', '男', 31, '主唱', '2024-10-25 20:45:38', '2021-04-16 15:43:28', 1);
INSERT INTO `band_member` VALUES (9, 'Yu Anqi', '男', 25, '键盘手', '2006-07-03 12:14:28', '2008-05-01 07:16:26', 1);
INSERT INTO `band_member` VALUES (10, 'Okamoto Shino', '女', 31, '吉他手', '2017-01-09 14:18:04', '2003-11-22 16:25:34', 3);

-- ----------------------------
-- Table structure for concert
-- ----------------------------
DROP TABLE IF EXISTS `concert`;
CREATE TABLE `concert`  (
  `concert_id` int(11) NOT NULL AUTO_INCREMENT COMMENT '演唱会id',
  `concert_name` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '演唱会名称',
  `hold_date` datetime NOT NULL COMMENT '举办时间',
  `location` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '举办地点',
  `band_id` int(20) NULL DEFAULT NULL COMMENT '乐队id',
  PRIMARY KEY (`concert_id`) USING BTREE,
  INDEX `band_id`(`band_id` ASC) USING BTREE,
  CONSTRAINT `concert_ibfk_1` FOREIGN KEY (`band_id`) REFERENCES `band` (`band_id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 101 CHARACTER SET = utf8 COLLATE = utf8_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of concert
-- ----------------------------
INSERT INTO `concert` VALUES (1, 'Inoue Akina', '2018-10-30 22:45:59', '金坛', 2);
INSERT INTO `concert` VALUES (2, 'Mo Tak Wah', '2011-10-26 23:18:12', '广州', 1);
INSERT INTO `concert` VALUES (3, 'Lin Zitao', '2011-09-09 11:18:31', '南京', 2);

-- ----------------------------
-- Table structure for fan
-- ----------------------------
DROP TABLE IF EXISTS `fan`;
CREATE TABLE `fan`  (
  `fan_id` int(11) NOT NULL AUTO_INCREMENT COMMENT '粉丝id',
  `fan_name` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '粉丝姓名',
  `gender` enum('男','女') CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '性别',
  `age` int(11) NULL DEFAULT NULL COMMENT '年龄',
  `occupation` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '职业',
  `education` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '学历',
  PRIMARY KEY (`fan_id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1001 CHARACTER SET = utf8 COLLATE = utf8_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of fan
-- ----------------------------
INSERT INTO `fan` VALUES (1, 'Hsuan Lai Yan', '男', 55, '医生', '高中');
INSERT INTO `fan` VALUES (2, 'Sean Gonzalez', '女', 35, '老师', '大学');
INSERT INTO `fan` VALUES (3, 'Hirano Misaki', '男', 36, '医生', '硕士');
INSERT INTO `fan` VALUES (4, '张子韬', '男', 50, '学生', '大学');
INSERT INTO `fan` VALUES (5, 'Dawn Simmons', '女', 18, '学生', '高中');
INSERT INTO `fan` VALUES (6, 'Fung Yu Ling', '女', 46, '老师', '大学');
INSERT INTO `fan` VALUES (7, 'Hashimoto Daichi', '女', 23, '律师', '硕士');
INSERT INTO `fan` VALUES (8, 'vxf', '男', 18, '老师', '高中');
INSERT INTO `fan` VALUES (9, 'Cai Shihan', '女', 30, '老师', '硕士');
INSERT INTO `fan` VALUES (10, 'Huang Anqi', '男', 54, '学生', '大学');
INSERT INTO `fan` VALUES (11, 'Mui Chun Yu', '女', 50, '医生', '硕士');
INSERT INTO `fan` VALUES (12, '邓杰宏', '女', 52, '老师', '高中');
INSERT INTO `fan` VALUES (13, 'Marvin Mendoza', '女', 37, '律师', '大学');
INSERT INTO `fan` VALUES (14, 'Shibata Itsuki', '男', 24, '老师', '大学');
INSERT INTO `fan` VALUES (15, 'To Tsz Hin', '男', 22, '医生', '硕士');
INSERT INTO `fan` VALUES (16, 'Liang Anqi', '女', 47, '学生', '高中');
INSERT INTO `fan` VALUES (17, 'Fukuda Seiko', '男', 20, '老师', '大学');
INSERT INTO `fan` VALUES (18, 'Du Jiehong', '男', 31, '律师', '高中');
INSERT INTO `fan` VALUES (19, 'Randall Henderson', '女', 58, '医生', '大学');
INSERT INTO `fan` VALUES (20, 'Phillip Shaw', '男', 38, '律师', '大学');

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

-- ----------------------------
-- Table structure for fan_join_concert
-- ----------------------------
DROP TABLE IF EXISTS `fan_join_concert`;
CREATE TABLE `fan_join_concert`  (
  `fjc_id` int(11) NOT NULL AUTO_INCREMENT COMMENT '关联id',
  `fan_id` int(11) NOT NULL COMMENT '粉丝id',
  `concert_id` int(11) NOT NULL COMMENT '演唱会id',
  PRIMARY KEY (`fjc_id`) USING BTREE,
  UNIQUE INDEX `fan_id`(`fan_id` ASC, `concert_id` ASC) USING BTREE,
  INDEX `concert_id`(`concert_id` ASC) USING BTREE,
  CONSTRAINT `fan_join_concert_ibfk_1` FOREIGN KEY (`fan_id`) REFERENCES `fan` (`fan_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `fan_join_concert_ibfk_2` FOREIGN KEY (`concert_id`) REFERENCES `concert` (`concert_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 201 CHARACTER SET = utf8 COLLATE = utf8_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of fan_join_concert
-- ----------------------------
INSERT INTO `fan_join_concert` VALUES (3, 1, 1);
INSERT INTO `fan_join_concert` VALUES (5, 3, 2);
INSERT INTO `fan_join_concert` VALUES (1, 10, 1);
INSERT INTO `fan_join_concert` VALUES (4, 17, 1);
INSERT INTO `fan_join_concert` VALUES (2, 18, 2);

-- ----------------------------
-- Table structure for fan_like_album
-- ----------------------------
DROP TABLE IF EXISTS `fan_like_album`;
CREATE TABLE `fan_like_album`  (
  `fla_id` int(11) NOT NULL AUTO_INCREMENT COMMENT '关联id',
  `fan_id` int(11) NOT NULL COMMENT '粉丝id',
  `album_id` int(11) NOT NULL COMMENT '专辑id',
  PRIMARY KEY (`fla_id`) USING BTREE,
  UNIQUE INDEX `fan_id`(`fan_id` ASC, `album_id` ASC) USING BTREE,
  INDEX `album_id`(`album_id` ASC) USING BTREE,
  CONSTRAINT `fan_like_album_ibfk_1` FOREIGN KEY (`fan_id`) REFERENCES `fan` (`fan_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `fan_like_album_ibfk_2` FOREIGN KEY (`album_id`) REFERENCES `album` (`album_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 201 CHARACTER SET = utf8 COLLATE = utf8_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of fan_like_album
-- ----------------------------
INSERT INTO `fan_like_album` VALUES (2, 1, 2);
INSERT INTO `fan_like_album` VALUES (11, 2, 6);
INSERT INTO `fan_like_album` VALUES (17, 3, 7);
INSERT INTO `fan_like_album` VALUES (8, 4, 3);
INSERT INTO `fan_like_album` VALUES (12, 5, 10);
INSERT INTO `fan_like_album` VALUES (3, 6, 12);
INSERT INTO `fan_like_album` VALUES (9, 7, 9);
INSERT INTO `fan_like_album` VALUES (20, 8, 8);
INSERT INTO `fan_like_album` VALUES (4, 9, 6);
INSERT INTO `fan_like_album` VALUES (18, 10, 6);
INSERT INTO `fan_like_album` VALUES (10, 11, 7);
INSERT INTO `fan_like_album` VALUES (14, 12, 1);
INSERT INTO `fan_like_album` VALUES (16, 13, 7);
INSERT INTO `fan_like_album` VALUES (13, 14, 6);
INSERT INTO `fan_like_album` VALUES (7, 15, 2);
INSERT INTO `fan_like_album` VALUES (5, 16, 2);
INSERT INTO `fan_like_album` VALUES (19, 17, 2);
INSERT INTO `fan_like_album` VALUES (6, 18, 8);
INSERT INTO `fan_like_album` VALUES (1, 19, 6);
INSERT INTO `fan_like_album` VALUES (15, 20, 11);

-- ----------------------------
-- Table structure for fan_like_band
-- ----------------------------
DROP TABLE IF EXISTS `fan_like_band`;
CREATE TABLE `fan_like_band`  (
  `flb_id` int(11) NOT NULL AUTO_INCREMENT COMMENT '关联id',
  `fan_id` int(11) NOT NULL COMMENT '粉丝id',
  `band_id` int(11) NOT NULL COMMENT '乐队id',
  PRIMARY KEY (`flb_id`) USING BTREE,
  UNIQUE INDEX `fan_id`(`fan_id` ASC, `band_id` ASC) USING BTREE,
  INDEX `band_id`(`band_id` ASC) USING BTREE,
  CONSTRAINT `fan_like_band_ibfk_1` FOREIGN KEY (`fan_id`) REFERENCES `fan` (`fan_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `fan_like_band_ibfk_2` FOREIGN KEY (`band_id`) REFERENCES `band` (`band_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 158 CHARACTER SET = utf8 COLLATE = utf8_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of fan_like_band
-- ----------------------------
INSERT INTO `fan_like_band` VALUES (20, 1, 3);
INSERT INTO `fan_like_band` VALUES (3, 2, 5);
INSERT INTO `fan_like_band` VALUES (17, 3, 1);
INSERT INTO `fan_like_band` VALUES (1, 4, 1);
INSERT INTO `fan_like_band` VALUES (5, 5, 5);
INSERT INTO `fan_like_band` VALUES (11, 6, 3);
INSERT INTO `fan_like_band` VALUES (19, 7, 5);
INSERT INTO `fan_like_band` VALUES (16, 8, 1);
INSERT INTO `fan_like_band` VALUES (9, 9, 4);
INSERT INTO `fan_like_band` VALUES (2, 10, 2);
INSERT INTO `fan_like_band` VALUES (6, 11, 3);
INSERT INTO `fan_like_band` VALUES (7, 12, 5);
INSERT INTO `fan_like_band` VALUES (14, 13, 5);
INSERT INTO `fan_like_band` VALUES (15, 14, 4);
INSERT INTO `fan_like_band` VALUES (8, 15, 1);
INSERT INTO `fan_like_band` VALUES (10, 16, 1);
INSERT INTO `fan_like_band` VALUES (4, 17, 5);
INSERT INTO `fan_like_band` VALUES (12, 18, 4);
INSERT INTO `fan_like_band` VALUES (18, 19, 5);
INSERT INTO `fan_like_band` VALUES (13, 20, 3);

-- ----------------------------
-- Table structure for fan_like_song
-- ----------------------------
DROP TABLE IF EXISTS `fan_like_song`;
CREATE TABLE `fan_like_song`  (
  `fls_id` int(11) NOT NULL AUTO_INCREMENT COMMENT '关联id',
  `fan_id` int(11) NOT NULL COMMENT '粉丝id',
  `song_id` int(11) NOT NULL COMMENT '歌曲id',
  PRIMARY KEY (`fls_id`) USING BTREE,
  UNIQUE INDEX `fan_id`(`fan_id` ASC, `song_id` ASC) USING BTREE,
  INDEX `song_id`(`song_id` ASC) USING BTREE,
  CONSTRAINT `fan_like_song_ibfk_1` FOREIGN KEY (`fan_id`) REFERENCES `fan` (`fan_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `fan_like_song_ibfk_2` FOREIGN KEY (`song_id`) REFERENCES `song` (`song_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 301 CHARACTER SET = utf8 COLLATE = utf8_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of fan_like_song
-- ----------------------------
INSERT INTO `fan_like_song` VALUES (15, 1, 4);
INSERT INTO `fan_like_song` VALUES (10, 2, 16);
INSERT INTO `fan_like_song` VALUES (11, 3, 7);
INSERT INTO `fan_like_song` VALUES (7, 4, 13);
INSERT INTO `fan_like_song` VALUES (14, 5, 16);
INSERT INTO `fan_like_song` VALUES (9, 6, 5);
INSERT INTO `fan_like_song` VALUES (5, 7, 20);
INSERT INTO `fan_like_song` VALUES (8, 8, 6);
INSERT INTO `fan_like_song` VALUES (3, 9, 16);
INSERT INTO `fan_like_song` VALUES (6, 10, 6);
INSERT INTO `fan_like_song` VALUES (18, 11, 10);
INSERT INTO `fan_like_song` VALUES (19, 12, 17);
INSERT INTO `fan_like_song` VALUES (12, 13, 4);
INSERT INTO `fan_like_song` VALUES (17, 14, 3);
INSERT INTO `fan_like_song` VALUES (1, 15, 19);
INSERT INTO `fan_like_song` VALUES (20, 16, 14);
INSERT INTO `fan_like_song` VALUES (2, 17, 1);
INSERT INTO `fan_like_song` VALUES (13, 18, 18);
INSERT INTO `fan_like_song` VALUES (4, 19, 16);
INSERT INTO `fan_like_song` VALUES (16, 20, 3);

-- ----------------------------
-- Table structure for song
-- ----------------------------
DROP TABLE IF EXISTS `song`;
CREATE TABLE `song`  (
  `song_id` int(11) NOT NULL AUTO_INCREMENT COMMENT '歌曲id',
  `song_name` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '歌曲名称',
  `song_writer` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '歌曲作者',
  `album_id` int(11) NULL DEFAULT NULL COMMENT '所属专辑id',
  PRIMARY KEY (`song_id`) USING BTREE,
  INDEX `album_id`(`album_id` ASC) USING BTREE,
  CONSTRAINT `song_ibfk_1` FOREIGN KEY (`album_id`) REFERENCES `album` (`album_id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 501 CHARACTER SET = utf8 COLLATE = utf8_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of song
-- ----------------------------
INSERT INTO `song` VALUES (1, 'Hao Xiuying', '郝秀英', 3);
INSERT INTO `song` VALUES (2, 'Doris Chen', 'Doris Chen', 12);
INSERT INTO `song` VALUES (3, 'Yau Ka Ming', 'Yau Ka Ming', 3);
INSERT INTO `song` VALUES (4, 'Kinoshita Hana', 'Kinoshita Hana', 6);
INSERT INTO `song` VALUES (5, 'Sylvia Rice', 'Sylvia Rice', 1);
INSERT INTO `song` VALUES (6, 'Maeda Ayano', 'Maeda Ayano', 5);
INSERT INTO `song` VALUES (7, 'Cho Wai Man', 'Cho Wai Man', 2);
INSERT INTO `song` VALUES (8, 'Dai Xiuying', '戴秀英', 3);
INSERT INTO `song` VALUES (9, 'Arimura Sakura', 'Arimura Sakura', 4);
INSERT INTO `song` VALUES (10, 'Meng Sai Wing', 'Meng Sai Wing', 12);
INSERT INTO `song` VALUES (11, 'Kong Ziyi', '孔子异', 7);
INSERT INTO `song` VALUES (12, 'Chu Ting Fung', 'Chu Ting Fung', 4);
INSERT INTO `song` VALUES (13, 'Chow Yun Fat', 'Chow Yun Fat', 12);
INSERT INTO `song` VALUES (14, 'Tong Tin Lok', 'Tong Tin Lok', 8);
INSERT INTO `song` VALUES (15, 'Tsui Kwok Kuen', 'Tsui Kwok Kuen', 12);
INSERT INTO `song` VALUES (16, 'Maruyama Daisuke', 'Maruyama Daisuke', 2);
INSERT INTO `song` VALUES (17, 'Thomas Phillips', 'Thomas Phillips', 4);
INSERT INTO `song` VALUES (18, 'Chiba Yuto', 'Chiba Yuto', 12);
INSERT INTO `song` VALUES (19, 'Yeow Lai Yan', 'Yeow Lai Yan', 7);
INSERT INTO `song` VALUES (20, 'Wei Lu', 'Wei Lu', 8);

-- ----------------------------
-- Table structure for band_song
-- ----------------------------
DROP TABLE IF EXISTS `band_song`;
CREATE TABLE `band_song`  (
  `bs_id` int(11) NOT NULL AUTO_INCREMENT COMMENT '关联id',
  `band_id` int(20) NOT NULL COMMENT '乐队id',
  `song_id` int(11) NOT NULL COMMENT '歌曲id',
  PRIMARY KEY (`bs_id`) USING BTREE,
  UNIQUE INDEX `band_id`(`band_id` ASC, `song_id` ASC) USING BTREE,
  INDEX `song_id`(`song_id` ASC) USING BTREE,
  CONSTRAINT `band_song_ibfk_1` FOREIGN KEY (`band_id`) REFERENCES `band` (`band_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `band_song_ibfk_2` FOREIGN KEY (`song_id`) REFERENCES `song` (`song_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 201 CHARACTER SET = utf8 COLLATE = utf8_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of band_song
-- ----------------------------
INSERT INTO `band_song` VALUES (1, 1, 3);
INSERT INTO `band_song` VALUES (2, 1, 4);
INSERT INTO `band_song` VALUES (3, 1, 8);
INSERT INTO `band_song` VALUES (4, 1, 10);
INSERT INTO `band_song` VALUES (5, 1, 12);
INSERT INTO `band_song` VALUES (6, 2, 7);
INSERT INTO `band_song` VALUES (7, 3, 1);
INSERT INTO `band_song` VALUES (8, 3, 2);
INSERT INTO `band_song` VALUES (9, 3, 3);
INSERT INTO `band_song` VALUES (10, 3, 6);
INSERT INTO `band_song` VALUES (11, 3, 11);

-- ----------------------------
-- View structure for album_ranking
-- ----------------------------
DROP VIEW IF EXISTS `album_ranking`;
CREATE ALGORITHM = UNDEFINED SQL SECURITY DEFINER VIEW `album_ranking` AS select row_number() OVER (ORDER BY `album`.`avg_score` desc )  AS `ranking`,`album`.`album_id` AS `album_id`,`album`.`album_name` AS `album_name`,`album`.`avg_score` AS `avg_score`,(select count(0) from `album_review` where (`album_review`.`album_id` = `album`.`album_id`)) AS `review_count` from `album` where (`album`.`avg_score` > 0) order by `album`.`avg_score` desc limit 10;

-- ----------------------------
-- View structure for band1_view
-- ----------------------------
DROP VIEW IF EXISTS `band1_view`;
CREATE ALGORITHM = UNDEFINED SQL SECURITY DEFINER VIEW `band1_view` AS select `fan`.`fan_name` AS `fan_name`,`fan`.`gender` AS `gender`,`fan`.`age` AS `age`,`fan`.`occupation` AS `occupation`,`fan`.`education` AS `education`,`album_review`.`review_content` AS `review_content`,`album_review`.`score` AS `score`,`album_review`.`review_time` AS `review_time`,`album`.`album_name` AS `album_name`,`album`.`band_id` AS `band_id` from ((`fan` join `album_review` on((`fan`.`fan_id` = `album_review`.`fan_id`))) join `album` on((`album_review`.`album_id` = `album`.`album_id`))) where (`album`.`band_id` = 1);

-- ----------------------------
-- View structure for concert_count
-- ----------------------------
DROP VIEW IF EXISTS `concert_count`;
CREATE ALGORITHM = UNDEFINED SQL SECURITY DEFINER VIEW `concert_count` AS select `c`.`concert_name` AS `concert_name`,`c`.`hold_date` AS `hold_date`,`c`.`location` AS `location`,count(`fjc`.`fan_id`) AS `join_count` from (`concert` `c` left join `fan_join_concert` `fjc` on((`c`.`concert_id` = `fjc`.`concert_id`))) where (`c`.`band_id` = 1) group by `c`.`concert_id`,`c`.`concert_name`,`c`.`hold_date`,`c`.`location` order by `join_count` desc;

-- ----------------------------
-- View structure for fan_count
-- ----------------------------
DROP VIEW IF EXISTS `fan_count`;
CREATE ALGORITHM = UNDEFINED SQL SECURITY DEFINER VIEW `fan_count` AS select count(distinct `f`.`fan_id`) AS `total_fan_count`,min(`f`.`age`) AS `min_age`,max(`f`.`age`) AS `max_age`,count((case when (`f`.`gender` = '男') then 1 end)) AS `male_count`,count((case when (`f`.`gender` = '女') then 1 end)) AS `female_count`,group_concat(distinct `f`.`occupation` separator ',') AS `occupation_list`,group_concat(distinct `f`.`education` separator ',') AS `education_list` from (`fan` `f` join `fan_like_band` `flb` on((`f`.`fan_id` = `flb`.`fan_id`))) where (`flb`.`band_id` = 1);

-- ----------------------------
-- View structure for song_count
-- ----------------------------
DROP VIEW IF EXISTS `song_count`;
CREATE ALGORITHM = UNDEFINED SQL SECURITY DEFINER VIEW `song_count` AS select `s`.`song_name` AS `song_name`,ifnull(count(`fls`.`fan_id`),0) AS `like_count` from (((`song` `s` join `album` `a` on((`s`.`album_id` = `a`.`album_id`))) join `band` `b` on((`a`.`band_id` = `b`.`band_id`))) left join `fan_like_song` `fls` on((`s`.`song_id` = `fls`.`song_id`))) where (`b`.`band_id` = 1) group by `s`.`song_id`,`s`.`song_name` order by `like_count` desc;

-- ----------------------------
-- Triggers structure for table album_review
-- ----------------------------
DROP TRIGGER IF EXISTS `score_i`;
delimiter ;;
CREATE TRIGGER `score_i` AFTER INSERT ON `album_review` FOR EACH ROW BEGIN
    -- 计算对应专辑的平均分，更新到album表
    UPDATE album 
    SET avg_score = (
        SELECT IFNULL(AVG(score), 0)
        FROM album_review 
        WHERE album_review.album_id = NEW.album_id
    ) 
    WHERE album.album_id = NEW.album_id;
END
;;
delimiter ;

-- ----------------------------
-- Triggers structure for table album_review
-- ----------------------------
DROP TRIGGER IF EXISTS `score_d`;
delimiter ;;
CREATE TRIGGER `score_d` AFTER DELETE ON `album_review` FOR EACH ROW BEGIN
    -- 计算对应专辑的平均分，更新到album表
    UPDATE album 
    SET avg_score = (
        SELECT IFNULL(AVG(score), 0)
        FROM album_review 
        WHERE album_review.album_id = OLD.album_id
    ) 
    WHERE album.album_id = OLD.album_id;
END
;;
delimiter ;

-- ----------------------------
-- Triggers structure for table album_review
-- ----------------------------
DROP TRIGGER IF EXISTS `score_u`;
delimiter ;;
CREATE TRIGGER `score_u` AFTER UPDATE ON `album_review` FOR EACH ROW BEGIN
    -- 更新评论后，重新计算对应专辑的平均分
    UPDATE album 
    SET avg_score = (
        SELECT IFNULL(AVG(score), 0)
        FROM album_review 
        WHERE album_review.album_id = NEW.album_id
    ) 
    WHERE album.album_id = NEW.album_id;
END
;;
delimiter ;

-- ----------------------------
-- Triggers structure for table band_member
-- ----------------------------
DROP TRIGGER IF EXISTS `member_i`;
delimiter ;;
CREATE TRIGGER `member_i` AFTER INSERT ON `band_member` FOR EACH ROW BEGIN
    -- 更新对应乐队的成员数
    UPDATE band 
    SET member_count = (
        SELECT COUNT(*) FROM band_member WHERE band_id = NEW.band_id
    ) 
    WHERE band_id = NEW.band_id;
END
;;
delimiter ;

-- ----------------------------
-- Triggers structure for table band_member
-- ----------------------------
DROP TRIGGER IF EXISTS `member_d`;
delimiter ;;
CREATE TRIGGER `member_d` AFTER DELETE ON `band_member` FOR EACH ROW BEGIN
    -- 删除成员后，更新对应乐队的成员数
    UPDATE band 
    SET member_count = (
        SELECT COUNT(*) FROM band_member WHERE band_id = OLD.band_id
    ) 
    WHERE band_id = OLD.band_id;  -- OLD.band_id = 被删除成员所属乐队ID
END
;;
delimiter ;

SET FOREIGN_KEY_CHECKS = 1;

-- ----------------------------
-- 修复所有表的 AUTO_INCREMENT 值，确保新增数据时ID在现有基础上加一
-- 使用动态SQL来解决MySQL不支持在ALTER TABLE中使用变量的问题
-- ----------------------------

-- 修复 band_member 表的 AUTO_INCREMENT
SET @max_member_id = (SELECT IFNULL(MAX(member_id), 0) FROM band_member);
SET @next_member_id = GREATEST(@max_member_id + 1, 1);
SET @sql = CONCAT('ALTER TABLE band_member AUTO_INCREMENT = ', @next_member_id);
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- 修复 band 表的 AUTO_INCREMENT
SET @max_band_id = (SELECT IFNULL(MAX(band_id), 0) FROM band);
SET @next_band_id = GREATEST(@max_band_id + 1, 1);
SET @sql = CONCAT('ALTER TABLE band AUTO_INCREMENT = ', @next_band_id);
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- 修复 album 表的 AUTO_INCREMENT
SET @max_album_id = (SELECT IFNULL(MAX(album_id), 0) FROM album);
SET @next_album_id = GREATEST(@max_album_id + 1, 1);
SET @sql = CONCAT('ALTER TABLE album AUTO_INCREMENT = ', @next_album_id);
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- 修复 song 表的 AUTO_INCREMENT
SET @max_song_id = (SELECT IFNULL(MAX(song_id), 0) FROM song);
SET @next_song_id = GREATEST(@max_song_id + 1, 1);
SET @sql = CONCAT('ALTER TABLE song AUTO_INCREMENT = ', @next_song_id);
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- 修复 concert 表的 AUTO_INCREMENT
SET @max_concert_id = (SELECT IFNULL(MAX(concert_id), 0) FROM concert);
SET @next_concert_id = GREATEST(@max_concert_id + 1, 1);
SET @sql = CONCAT('ALTER TABLE concert AUTO_INCREMENT = ', @next_concert_id);
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- 修复 fan 表的 AUTO_INCREMENT
SET @max_fan_id = (SELECT IFNULL(MAX(fan_id), 0) FROM fan);
SET @next_fan_id = GREATEST(@max_fan_id + 1, 1);
SET @sql = CONCAT('ALTER TABLE fan AUTO_INCREMENT = ', @next_fan_id);
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- 修复 user 表的 AUTO_INCREMENT
SET @max_user_id = (SELECT IFNULL(MAX(user_id), 0) FROM user);
SET @next_user_id = GREATEST(@max_user_id + 1, 1);
SET @sql = CONCAT('ALTER TABLE user AUTO_INCREMENT = ', @next_user_id);
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;
