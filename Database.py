import sqlite3

DATABASE = "students.db"

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row   # allows column access by name
    return conn