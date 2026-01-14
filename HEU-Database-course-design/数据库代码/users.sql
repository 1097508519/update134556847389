CREATE USER IF NOT EXISTS 'fan1'@'localhost' IDENTIFIED BY PASSWORD '123456';
CREATE USER IF NOT EXISTS 'admin1'@'localhost' IDENTIFIED BY PASSWORD '123456';
CREATE USER IF NOT EXISTS 'band1'@'localhost' IDENTIFIED BY PASSWORD '123456';

GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, DROP, RELOAD, SHUTDOWN, PROCESS, FILE, REFERENCES, INDEX, ALTER, SHOW DATABASES, SUPER, CREATE TEMPORARY TABLES, LOCK TABLES, EXECUTE, REPLICATION SLAVE, REPLICATION CLIENT, CREATE VIEW, SHOW VIEW, CREATE ROUTINE, ALTER ROUTINE, CREATE USER, EVENT, TRIGGER ON *.* TO `admin1`@`localhost` WITH GRANT OPTION
GRANT ALL PRIVILEGES ON `bandnew`.* TO `admin1`@`localhost` WITH GRANT OPTION
GRANT `admin`@`localhost` TO `admin1`@`localhost`

GRANT USAGE ON *.* TO `band1`@`localhost`
GRANT SELECT, SELECT (`album_id`, `fan_id`, `review_content`, `review_id`, `review_time`, `score`) ON `bandnew`.`album_review` TO `band1`@`localhost`
GRANT SELECT, SELECT (`album_id`, `album_intro`, `album_name`, `band_id`, `publish_date`), INSERT, INSERT (`album_id`, `album_intro`, `album_name`, `band_id`, `publish_date`), UPDATE, UPDATE (`album_id`, `album_intro`, `album_name`, `band_id`, `publish_date`), REFERENCES, REFERENCES (`album_id`, `album_intro`, `album_name`, `band_id`, `publish_date`) ON `bandnew`.`album` TO `band1`@`localhost`
GRANT SELECT, SELECT (`age`, `band_id`, `gender`, `join_date`, `leave_date`, `member_id`, `member_name`, `role`), INSERT, INSERT (`age`, `band_id`, `gender`, `join_date`, `leave_date`, `member_id`, `member_name`, `role`), UPDATE, UPDATE (`age`, `band_id`, `gender`, `join_date`, `leave_date`, `member_id`, `member_name`, `role`), REFERENCES, REFERENCES (`age`, `band_id`, `gender`, `join_date`, `leave_date`, `member_id`, `member_name`, `role`) ON `bandnew`.`band_member` TO `band1`@`localhost`
GRANT SELECT, SELECT (`band_id`, `band_intro`, `band_name`, `captain_id`, `establish_data`, `member_count`), INSERT, INSERT (`band_id`, `band_intro`, `band_name`, `captain_id`, `establish_data`, `member_count`), UPDATE, UPDATE (`band_id`, `band_intro`, `band_name`, `captain_id`, `establish_data`, `member_count`), REFERENCES, REFERENCES (`band_id`, `band_intro`, `band_name`, `captain_id`, `establish_data`, `member_count`) ON `bandnew`.`band` TO `band1`@`localhost`
GRANT SELECT, SELECT (`band_id`, `concert_id`, `concert_name`, `hold_date`, `location`), INSERT, INSERT (`band_id`, `concert_id`, `concert_name`, `hold_date`, `location`), UPDATE, UPDATE (`band_id`, `concert_id`, `concert_name`, `hold_date`, `location`), REFERENCES, REFERENCES (`band_id`, `concert_id`, `concert_name`, `hold_date`, `location`) ON `bandnew`.`concert` TO `band1`@`localhost`
GRANT SELECT, SELECT (`age`, `education`, `fan_id`, `fan_name`, `gender`, `occupation`) ON `bandnew`.`fan` TO `band1`@`localhost`
GRANT SELECT, SELECT (`album_id`, `song_id`, `song_name`, `song_writer`), INSERT, INSERT (`album_id`, `song_id`, `song_name`, `song_writer`), UPDATE, UPDATE (`album_id`, `song_id`, `song_name`, `song_writer`), REFERENCES, REFERENCES (`album_id`, `song_id`, `song_name`, `song_writer`) ON `bandnew`.`song` TO `band1`@`localhost`

GRANT USAGE ON *.* TO `fan1`@`localhost`
GRANT SELECT, SELECT (`album_id`, `fan_id`, `review_content`, `review_id`, `review_time`, `score`), INSERT, INSERT (`album_id`, `fan_id`, `review_content`, `review_id`, `review_time`, `score`), UPDATE, UPDATE (`album_id`, `fan_id`, `review_content`, `review_id`, `review_time`, `score`), REFERENCES, REFERENCES (`album_id`, `fan_id`, `review_content`, `review_id`, `review_time`, `score`) ON `bandnew`.`album_review` TO `fan1`@`localhost`
GRANT SELECT, SELECT (`album_id`, `album_intro`, `album_name`, `avg_score`, `band_id`, `publish_date`) ON `bandnew`.`album` TO `fan1`@`localhost`
GRANT SELECT, SELECT (`age`, `band_id`, `gender`, `join_date`, `leave_date`, `member_id`, `member_name`, `role`) ON `bandnew`.`band_member` TO `fan1`@`localhost`
GRANT SELECT, SELECT (`band_id`, `band_intro`, `band_name`, `captain_id`, `establish_data`, `member_count`) ON `bandnew`.`band` TO `fan1`@`localhost`
GRANT SELECT, SELECT (`band_id`, `concert_id`, `concert_name`, `hold_date`, `location`) ON `bandnew`.`concert` TO `fan1`@`localhost`
GRANT SELECT, SELECT (`concert_id`, `fan_id`, `fjc_id`), INSERT, INSERT (`concert_id`, `fan_id`, `fjc_id`), UPDATE, UPDATE (`concert_id`, `fan_id`, `fjc_id`), REFERENCES, REFERENCES (`concert_id`, `fan_id`, `fjc_id`) ON `bandnew`.`fan_join_concert` TO `fan1`@`localhost`
GRANT SELECT, SELECT (`album_id`, `fan_id`, `fla_id`), INSERT, INSERT (`album_id`, `fan_id`, `fla_id`), UPDATE, UPDATE (`album_id`, `fan_id`, `fla_id`), REFERENCES, REFERENCES (`album_id`, `fan_id`, `fla_id`) ON `bandnew`.`fan_like_album` TO `fan1`@`localhost`
GRANT SELECT, SELECT (`band_id`, `fan_id`, `flb_id`), INSERT, INSERT (`band_id`, `fan_id`, `flb_id`), UPDATE, UPDATE (`band_id`, `fan_id`, `flb_id`), REFERENCES, REFERENCES (`band_id`, `fan_id`, `flb_id`) ON `bandnew`.`fan_like_band` TO `fan1`@`localhost`
GRANT SELECT, SELECT (`fan_id`, `fls_id`, `song_id`), INSERT, INSERT (`fan_id`, `fls_id`, `song_id`), UPDATE, UPDATE (`fan_id`, `fls_id`, `song_id`), REFERENCES, REFERENCES (`fan_id`, `fls_id`, `song_id`) ON `bandnew`.`fan_like_song` TO `fan1`@`localhost`
GRANT SELECT, SELECT (`age`, `education`, `fan_id`, `fan_name`, `gender`, `occupation`), INSERT, INSERT (`age`, `education`, `fan_id`, `fan_name`, `gender`, `occupation`), UPDATE, UPDATE (`age`, `education`, `fan_id`, `fan_name`, `gender`, `occupation`), REFERENCES, REFERENCES (`age`, `education`, `fan_id`, `fan_name`, `gender`, `occupation`) ON `bandnew`.`fan` TO `fan1`@`localhost`
GRANT SELECT, SELECT (`album_id`, `song_id`, `song_name`, `song_writer`) ON `bandnew`.`song` TO `fan1`@`localhost`
