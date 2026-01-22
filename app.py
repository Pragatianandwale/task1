from flask import Flask, render_template, request, redirect, url_for, session, flash
import mysql.connector
from flask_socketio import SocketIO, emit
import threading
import time

from mysql.connector import IntegrityError

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to a random secret key
socketio = SocketIO(app)

def get_db_connection():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='codevocado_db'
    )
    return conn

def get_dashboard_data():
    conn = get_db_connection()
    data = {}
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM users")
        data['registered_users'] = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM tests")
        data['total_tests'] = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM tests WHERE status = 'running'")
        data['running_tests'] = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM tests WHERE status = 'completed'")
        data['pending_results'] = cursor.fetchone()[0]  # Assuming completed means results pending
        cursor.execute("SELECT id, title, start_time, time_limit, status FROM tests ORDER BY created_at DESC")
        data['assessments'] = cursor.fetchall()
        conn.close()
    return data

@app.route('/')
def home():
    return render_template('combined.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            try:
                cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
                connection.commit()
                connection.close()
                session['username'] = username
                flash('Signup successful! You are now logged in.', 'success')
                return redirect(url_for('home'))
            except IntegrityError:
                flash('Username already exists. Please choose another.', 'error')
                connection.close()
        else:
            flash('Database connection failed', 'error')
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))
            user = cursor.fetchone()
            connection.close()
            if user:
                session['username'] = username
                flash('Login successful!', 'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Invalid credentials', 'error')
        else:
            flash('Database connection failed', 'error')
    return render_template('login.html')

@app.route('/book_demo', methods=['GET', 'POST'])
def book_demo():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        message = request.form.get('message', '')
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            cursor.execute("INSERT INTO demo_bookings (name, email, phone, message) VALUES (%s, %s, %s, %s)", (name, email, phone, message))
        
            connection.commit()
            connection.close()
            flash('Demo request submitted successfully!', 'success')
            return redirect(url_for('home'))
        else:
            flash('Database connection failed', 'error')
    return render_template('book-demo.html')

@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/second')
def second():
    return render_template('sceond-page.html')

@app.route('/third')
def third():
    return render_template('third-page.html')

@app.route('/fourth')
def fourth():
    return render_template('fourth-page.html')

@app.route('/fifth')
def fifth():
    return render_template('fifth-page.html')

@app.route('/connect_request')
def connect_request():
    return render_template('create-request.html')

@app.route('/create_test', methods=['GET', 'POST'])
def create_test():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form.get('description', '')
        user_id = session.get('username')  # Assuming username is id, but need to get id
        # For simplicity, assume username is unique, get id
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            cursor.execute("SELECT id FROM users WHERE username = %s", (user_id,))
            user = cursor.fetchone()
            if user:
                cursor.execute("INSERT INTO tests (title, description, created_by) VALUES (%s, %s, %s)", (title, description, user[0]))
        
                connection.commit()
                connection.close()
                flash('Test created successfully!', 'success')
                return redirect(url_for('home'))
            else:
                flash('User not found', 'error')
                connection.close()
        else:
            flash('Database connection failed', 'error')
    return render_template('create_test.html')

@app.route('/manage_assignments')
def manage_assignments():
    connection = get_db_connection()
    assignments = []
    if connection:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT a.id, t.title, u.username, a.assigned_at
            FROM assignments a
            JOIN tests t ON a.test_id = t.id
            JOIN users u ON a.user_id = u.id
        """)
        assignments = cursor.fetchall()
        connection.close()
    return render_template('manage_assignments.html', assignments=assignments)

@app.route('/dashboard')
def dashboard():
    data = get_dashboard_data()
    return render_template('dashboard.html', data=data)

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('home'))

def background_thread():
    while True:
        socketio.sleep(5)  # Update every 5 seconds
        data = get_dashboard_data()
        socketio.emit('update_dashboard', data, namespace='/dashboard')

@socketio.on('connect', namespace='/dashboard')
def handle_connect():
    print('Client connected to dashboard')
    emit('update_dashboard', get_dashboard_data())

if __name__ == '__main__':
    thread = threading.Thread(target=background_thread)
    thread.daemon = True
    thread.start()
    socketio.run(app, debug=True)