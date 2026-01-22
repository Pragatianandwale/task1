import mysql.connector

from mysql.connector import IntegrityError

def create_tables():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='codevocado_db'
    )
    cursor = conn.cursor()

    # Create users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(255) UNIQUE NOT NULL,
            password VARCHAR(255) NOT NULL
        )
    """)

    # Create demo_bookings table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS demo_bookings (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255) NOT NULL,
            phone VARCHAR(20) NOT NULL,
            message TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create tests table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tests (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(255) NOT NULL,
            description TEXT,
            created_by INT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (created_by) REFERENCES users(id)
        )
    """)

    # Create assignments table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assignments (
            id INT AUTO_INCREMENT PRIMARY KEY,
            test_id INT,
            user_id INT,
            assigned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (test_id) REFERENCES tests(id),
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Insert a sample user
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", ('admin', 'password'))
    except IntegrityError:
        pass  # User already exists

    conn.commit()
    cursor.close()
    conn.close()
    print("Database and tables created successfully")

if __name__ == '__main__':
    create_tables()