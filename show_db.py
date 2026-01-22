import mysql.connector

def show_data():
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='root',
            database='codevocado_db'
        )
        cursor = conn.cursor()

        # Show tables
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print("Tables in database:")
        for table in tables:
            print(table[0])

        # Show data in users
        print("\nUsers table:")
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()
        for user in users:
            print(user)

        # Show data in demo_bookings
        print("\nDemo bookings table:")
        cursor.execute("SELECT * FROM demo_bookings")
        bookings = cursor.fetchall()
        for booking in bookings:
            print(booking)

        cursor.close()
        conn.close()
    except mysql.connector.Error as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    show_data()