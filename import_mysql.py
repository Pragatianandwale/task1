import mysql.connector
from mysql.connector import Error

def import_sql_file(sql_file):
    try:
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