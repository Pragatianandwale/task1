import mysql.connector
from mysql.connector import Error

def import_sql_file(sql_file):
    try:
        # Create database if not exists
        temp_conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='root'
        )
        temp_cursor = temp_conn.cursor()
        temp_cursor.execute("CREATE DATABASE IF NOT EXISTS codevocado_db")
        temp_conn.commit()
        temp_cursor.close()
        temp_conn.close()
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='root',
            database='codevocado_db'
        )
        cursor = connection.cursor()

        with open(sql_file, 'r') as file:
            sql_script = file.read()

        # Split the script into individual statements
        statements = sql_script.split(';')
        for statement in statements:
            if statement.strip():
                try:
                    cursor.execute(statement)
                except mysql.connector.Error as e:
                    print(f"Error executing statement: {e}")
                    # Continue with next statement

        connection.commit()
        print("Data imported successfully")
    except Error as e:
        print(f"Error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == '__main__':
    import_sql_file('database.sql')