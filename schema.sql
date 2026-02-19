-- Create Database
CREATE DATABASE IF NOT EXISTS asset_management;
USE asset_management;

-- Users Table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'user'
);

-- Assets Table
CREATE TABLE IF NOT EXISTS assets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    asset_id VARCHAR(50) NOT NULL UNIQUE,
    description VARCHAR(255) NOT NULL,
    purchase_date DATE NOT NULL,
    cost DECIMAL(10, 2) NOT NULL,
    purchased_from VARCHAR(100),
    model VARCHAR(100),
    brand VARCHAR(100),
    serial_number VARCHAR(100),
    site VARCHAR(100),
    location VARCHAR(100),
    category VARCHAR(50),
    department VARCHAR(50),
    photo VARCHAR(255)
);

-- Insert Default Users
-- Password for admin: admin123 (pbkdf2:sha256 hash)
-- Password for user: user123 (pbkdf2:sha256 hash)
-- Note: The hashes below are examples. In a real app, generate them using werkzeug.security.generate_password_hash
-- I will use a python script to generate these hashes and insert them properly via SQLAlchemy or update this script with valid hashes if needed.
-- For now, let's assume we will seed via a python script or the first run of the app to ensure correct hashing method matches the app.

-- Placeholder for manual insertion if needed (hashes generated with Werkzeug default method):
-- admin: pbkdf2:sha256:600000$....
-- user: pbkdf2:sha256:600000$....
