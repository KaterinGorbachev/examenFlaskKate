DROP DATABASE IF EXISTS `kate_exam_users`; 
CREATE DATABASE `kate_exam_users` DEFAULT CHARACTER SET 'utf8'; 
USE `kate_exam_users`; 

/* CREATE TABLE `users` (
     `id` int(11) NOT NULL AUTO_INCREMENT,
      `email` TEXT NOT NULL,
      `password_hash` TEXT NOT NULL,
      `role` VARCHAR(25) NOT NULL,
      `favorite_1` JSON,
      `favorite_2` JSON,
      `favorite_3` JSON,
      `favorite_4` JSON,
      `favorite_5` JSON,
      
      PRIMARY KEY (`id`)
    ) ENGINE=InnoDB;


CREATE TABLE `favorites` (
     `id` int(11) NOT NULL AUTO_INCREMENT,
      `name` TEXT NOT NULL,
      `image` TEXT NOT NULL,
      
      `user_id` int(11) NOT NULL,
      
      PRIMARY KEY (`id`), 
      Foreign Key (`user_id`) REFERENCES users(`id`)
    ) ENGINE=InnoDB;
 */


INSERT INTO users(email, password_hash, role) VALUES ('testadmin', 'scrypt:32768:8:1$JpG41UVFodoTB3w9$0b2346124bca1771b22530d51e59040535290d523471e52b0053d8a2d58c7acb88226db1ef44ab711e30aebcd4a443ed329ff04c2df363c8f162725621ff2629', 'admin'); 


