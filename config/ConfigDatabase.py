import sqlite3

conn = sqlite3.connect("../students.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT,
    last_name TEXT,
    date_of_birth TEXT,
    major TEXT,
    personal_number TEXT,
    grades_json TEXT
)
""")

conn.commit()
conn.close()
