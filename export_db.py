import sqlite3

def export_db_to_sql(db_file, sql_file):
    conn = sqlite3.connect(db_file)
    with open(sql_file, 'w') as f:
        for line in conn.iterdump():
            f.write('%s\n' % line)
    conn.close()
    print(f"Database exported to {sql_file}")

if __name__ == '__main__':
    export_db_to_sql('codevocado.db', 'database.sql')