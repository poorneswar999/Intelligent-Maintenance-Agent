CREATE DATABASE IF NOT EXISTS maintenance_agent_db CHARACTER SET utf8mb4;
USE maintenance_agent_db;

CREATE TABLE IF NOT EXISTS maintenance_complaints (
    id INT PRIMARY KEY AUTO_INCREMENT,
    complaint TEXT NOT NULL,
    category VARCHAR(50) NOT NULL,
    priority VARCHAR(20) NOT NULL,
    explanation TEXT,
    status VARCHAR(20) NOT NULL DEFAULT 'Open',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
