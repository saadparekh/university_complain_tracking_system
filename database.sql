-- SQLite database schema for University Complaint Management System

-- Drop existing tables if they exist (for reinitialization)
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS complaints;
DROP TABLE IF EXISTS feedback;

-- Users table
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT CHECK(role IN ('student','admin')) NOT NULL,
    can_submit_complaint INTEGER NOT NULL DEFAULT 1,
    can_submit_feedback INTEGER NOT NULL DEFAULT 1
);

-- Complaints table
CREATE TABLE complaints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    category TEXT CHECK(category IN ('Hostel','WiFi','Canteen','Faculty','Library','Classroom')) NOT NULL,
    date TEXT NOT NULL,
    status TEXT CHECK(status IN ('Pending','Accepted','Rejected')) NOT NULL DEFAULT 'Pending',
    remark TEXT,
    FOREIGN KEY (student_id) REFERENCES users(id)
);
-- Feedback table
CREATE TABLE feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    rating INTEGER CHECK(rating BETWEEN 1 AND 5) NOT NULL,
    message TEXT,
    date TEXT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES users(id)
);

-- Insert sample admin and student users with plain text passwords
INSERT INTO users (name, email, password, role) VALUES
('Admin User', 'admin@gmail.com', 'admin123', 'admin'),
('maheen', 'maheen@gmail.com', 'maheen123', 'student'),
('saad', 'saad@gmail.com', 'saad123', 'student'),
('ali', 'ali@gmail.com', 'ali123', 'student'),
('ahmed', 'ahmed@gmail.com', 'ahmed123', 'student'),
('hamza', 'hamza@gmail.com', 'hamza123', 'student'),
('ahmad', 'ahmad@gmail.com', 'ahmad123', 'student'),
('umer', 'umer@gmail.com', 'umer123', 'student'),
('fahad', 'fahad@gmail.com', 'fahad123', 'student'),
('hassan', 'hassan@gmail.com', 'hassan123', 'student');
