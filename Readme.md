Complaint Management System
📝 Project Overview

The Complaint Management System is a web-based application developed using Python Flask and SQLite. The system is designed to help students submit complaints and feedback online, while administrators can manage complaints, update their status, and control user permissions through an admin dashboard.

This project demonstrates core concepts of web development, database management, authentication, and role-based access control, making it suitable for academic and practical learning purposes.

🚀 Features
👨‍🎓 Student Features

Secure login system

Submit complaints with category and description

View submitted complaints and their status

Submit feedback with ratings

View feedback history

Permission-based access (can be enabled/disabled by admin)

🛠️ Admin Features

Secure admin login

View all complaints submitted by students

Update complaint status and remarks

View all feedback submitted by students

Manage users (roles and permissions)

Enable/disable complaint and feedback submission per user

🛠️ Technologies Used

Backend: Python (Flask)

Frontend: HTML, CSS

Database: SQLite

Session Management: Flask Sessions

Deployment: Render

Server: Gunicorn

📂 Project Structure
ComplaintManagementSystem/
│
├── app.py
├── requirements.txt
├── database.sql
├── database.db
│
├── templates/
│   ├── index.html
│   ├── student_dashboard.html
│   ├── admin_dashboard.html
│   ├── manage_users.html
│   └── ...
│
└── static/
    ├── css/
    └── images/

⚙️ Installation & Setup (Local)

Clone the repository

git clone https://github.com/your-username/complaint-management-system.git


Install dependencies

pip install -r requirements.txt


Run the application

python app.py


The application will automatically create the SQLite database if it does not exist.

🌐 Deployment

This project is deployed on Render as a Python web service using Gunicorn.
SQLite is used for database storage, which is suitable for demo and academic purposes.

⚠️ Note: Render uses an ephemeral filesystem. Database data may reset if the service restarts. For production use, a persistent database such as PostgreSQL is recommended.

🔐 Authentication & Security

Role-based access control (Admin & Student)

Session-based authentication

Permissions managed by admin

Credentials are for demonstration purposes only

📄 License

This project is created for educational purposes and can be freely modified or extended.

✅ Future Enhancements

Password hashing for improved security

Email notifications

Persistent database (PostgreSQL)

File attachments for complaints