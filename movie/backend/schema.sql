-- schema.sql
-- Create database and tables for CineVerse Backend

CREATE DATABASE IF NOT EXISTS cineverse_db;
USE cineverse_db;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    role ENUM('Admin', 'Vendor') NOT NULL
);

CREATE TABLE IF NOT EXISTS movies (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    genre VARCHAR(50),
    language VARCHAR(50),
    duration_mins INT,
    status ENUM('Active', 'Inactive') DEFAULT 'Active'
);

CREATE TABLE IF NOT EXISTS theaters (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    location VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    booking_id VARCHAR(20) NOT NULL UNIQUE,
    movie_id INT,
    theater_id INT,
    seats VARCHAR(255) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    booking_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    status ENUM('Confirmed', 'Cancelled') DEFAULT 'Confirmed',
    FOREIGN KEY (movie_id) REFERENCES movies(id),
    FOREIGN KEY (theater_id) REFERENCES theaters(id)
);

CREATE TABLE IF NOT EXISTS payments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    booking_id VARCHAR(20),
    amount DECIMAL(10,2) NOT NULL,
    method ENUM('UPI', 'Card', 'Cash') NOT NULL,
    payment_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (booking_id) REFERENCES bookings(booking_id)
);

CREATE TABLE IF NOT EXISTS snacks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    stock INT DEFAULT 0
);

CREATE TABLE IF NOT EXISTS employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    role VARCHAR(50) NOT NULL,
    salary DECIMAL(10,2) NOT NULL,
    tickets_sold INT DEFAULT 0
);

-- Insert Dummy Data
INSERT IGNORE INTO users (username, password, role) VALUES 
('admin', 'admin123', 'Admin'),
('vendor', 'vendor123', 'Vendor');

INSERT IGNORE INTO movies (title, genre, language, duration_mins) VALUES 
('Leo', 'Action/Thriller', 'Tamil', 164),
('Avatar 2', 'Sci-Fi', 'English', 192),
('Joker', 'Drama', 'English', 122);

INSERT IGNORE INTO theaters (name, location) VALUES 
('PVR VR Mall', 'Chennai'),
('Sathyam Cinemas', 'Chennai'),
('Inox', 'Bangalore');

INSERT IGNORE INTO snacks (name, price, stock) VALUES 
('Popcorn (L)', 250.00, 100),
('Coke (M)', 150.00, 200),
('Nachos', 200.00, 50);

INSERT IGNORE INTO employees (name, role, salary, tickets_sold) VALUES 
('Ramesh K.', 'Box Office Manager', 35000.00, 1450),
('Suresh P.', 'Counter Staff', 25000.00, 800);
