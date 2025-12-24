import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session, flash
from datetime import datetime

# ================= APP CONFIG =================

app = Flask(__name__)
app.secret_key = 'your_secret_key'   # demo key (production me env var use hota hai)

DB_NAME = "database.db"

# ================= DATABASE =================

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    if not os.path.exists(DB_NAME):
        conn = get_db_connection()
        with open('database.sql', 'r') as f:
            conn.executescript(f.read())
        conn.commit()
        conn.close()

# ================= LOGIN =================

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()
        user = conn.execute(
            'SELECT * FROM users WHERE email=? AND password=?',
            (email, password)
        ).fetchone()
        conn.close()

        if user:
            session['user_id'] = user['id']
            session['role'] = user['role']
            session['name'] = user['name']

            if user['role'] == 'admin':
                return redirect(url_for('admin_dashboard'))
            return redirect(url_for('student_dashboard'))

        flash('Invalid credentials', 'danger')

    return render_template('index.html')

# ================= STUDENT =================

@app.route('/student/dashboard')
def student_dashboard():
    if 'user_id' not in session or session['role'] != 'student':
        return redirect(url_for('login'))

    conn = get_db_connection()
    complaints = conn.execute(
        'SELECT * FROM complaints WHERE student_id=?',
        (session['user_id'],)
    ).fetchall()

    feedbacks = conn.execute(
        'SELECT * FROM feedback WHERE student_id=?',
        (session['user_id'],)
    ).fetchall()
    conn.close()

    return render_template(
        'student_dashboard.html',
        complaints=complaints,
        feedbacks=feedbacks,
        name=session['name']
    )


@app.route('/submit_complaint', methods=['POST'])
def submit_complaint():
    if 'user_id' not in session or session['role'] != 'student':
        return redirect(url_for('login'))

    conn = get_db_connection()
    perm = conn.execute(
        'SELECT can_submit_complaint FROM users WHERE id=?',
        (session['user_id'],)
    ).fetchone()

    if not perm['can_submit_complaint']:
        flash('You are not allowed to submit complaints!', 'danger')
        conn.close()
        return redirect(url_for('student_dashboard'))

    title = request.form['title']
    description = request.form['description']
    category = request.form['category']
    date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    conn.execute(
        '''INSERT INTO complaints (student_id, title, description, category, date)
           VALUES (?, ?, ?, ?, ?)''',
        (session['user_id'], title, description, category, date)
    )
    conn.commit()
    conn.close()

    flash('Complaint submitted successfully!', 'success')
    return redirect(url_for('student_dashboard'))


@app.route('/submit_feedback', methods=['POST'])
def submit_feedback():
    if 'user_id' not in session or session['role'] != 'student':
        return redirect(url_for('login'))

    conn = get_db_connection()
    perm = conn.execute(
        'SELECT can_submit_feedback FROM users WHERE id=?',
        (session['user_id'],)
    ).fetchone()

    if not perm['can_submit_feedback']:
        flash('You are not allowed to submit feedback!', 'danger')
        conn.close()
        return redirect(url_for('student_dashboard'))

    rating = request.form['rating']
    message = request.form['message']
    date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    conn.execute(
        'INSERT INTO feedback (student_id, rating, message, date) VALUES (?,?,?,?)',
        (session['user_id'], rating, message, date)
    )
    conn.commit()
    conn.close()

    flash('Feedback submitted successfully!', 'success')
    return redirect(url_for('student_dashboard'))

# ================= ADMIN =================

@app.route('/admin/dashboard')
def admin_dashboard():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))

    conn = get_db_connection()
    complaints = conn.execute('SELECT * FROM complaints').fetchall()
    feedbacks = conn.execute('SELECT * FROM feedback').fetchall()
    conn.close()

    return render_template(
        'admin_dashboard.html',
        complaints=complaints,
        feedbacks=feedbacks,
        name=session['name']
    )


@app.route('/update_complaint/<int:complaint_id>', methods=['POST'])
def update_complaint(complaint_id):
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))

    status = request.form['status']
    remark = request.form.get('remark')

    conn = get_db_connection()
    conn.execute(
        'UPDATE complaints SET status=?, remark=? WHERE id=?',
        (status, remark, complaint_id)
    )
    conn.commit()
    conn.close()

    flash('Complaint status updated!', 'success')
    return redirect(url_for('admin_dashboard'))


@app.route('/admin/users')
def manage_users():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))

    conn = get_db_connection()
    users = conn.execute(
        '''SELECT id, name, email, role,
                  can_submit_complaint,
                  can_submit_feedback
           FROM users'''
    ).fetchall()
    conn.close()

    return render_template('manage_users.html', users=users, name=session['name'])


@app.route('/admin/update_user_permissions/<int:user_id>', methods=['POST'])
def update_user_permissions(user_id):
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))

    can_submit_complaint = 1 if request.form.get('can_submit_complaint') else 0
    can_submit_feedback = 1 if request.form.get('can_submit_feedback') else 0

    conn = get_db_connection()
    conn.execute(
        '''UPDATE users
           SET can_submit_complaint=?,
               can_submit_feedback=?
           WHERE id=?''',
        (can_submit_complaint, can_submit_feedback, user_id)
    )
    conn.commit()
    conn.close()

    flash('User permissions updated!', 'success')
    return redirect(url_for('manage_users'))


@app.route('/admin/update_user_role/<int:user_id>', methods=['POST'])
def update_user_role(user_id):
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))

    role = request.form['role']

    conn = get_db_connection()
    conn.execute(
        'UPDATE users SET role=? WHERE id=?',
        (role, user_id)
    )
    conn.commit()
    conn.close()

    flash('User role updated!', 'success')
    return redirect(url_for('manage_users'))

# ================= LOGOUT =================

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# ================= RUN =================

if __name__ == '__main__':
    init_db()
    app.run(host="0.0.0.0", port=10000)
