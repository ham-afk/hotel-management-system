-- Database setup for the Hotel Management System
-- Run this in MySQL before starting the app.

CREATE DATABASE IF NOT EXISTS hoteldb;
USE hoteldb;

CREATE TABLE IF NOT EXISTS admins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    room_type VARCHAR(20) NOT NULL,
    room_rate INT NOT NULL,
    check_in DATE NOT NULL,
    check_out DATE NOT NULL,
    days_stayed INT NOT NULL,
    total_room_cost INT NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'booked'
);

CREATE TABLE IF NOT EXISTS hotel_bills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100),
    booking_id INT,
    days_stayed INT,
    room_charge DECIMAL(10,2),
    gym_charge DECIMAL(10,2),
    swimming_pool_charge DECIMAL(10,2),
    spa_charge DECIMAL(10,2),
    total_amount DECIMAL(10,2),
    FOREIGN KEY (booking_id) REFERENCES bookings(id)
);
