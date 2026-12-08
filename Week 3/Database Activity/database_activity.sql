CREATE DATABASE IF NOT EXISTS python_demo;

USE python_demo;

CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    address VARCHAR(150),
    age INT
);

DESCRIBE students;
SELECT * FROM students;
