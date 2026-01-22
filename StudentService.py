import json

import Database

def get_students():
    conn = Database.get_db_connection()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return students

def get_student_with_id(student_id):
    conn = Database.get_db_connection()
    student = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()
    conn.close()
    return student

def add_student(student):
    conn = Database.get_db_connection()
    conn.execute("""
        INSERT INTO students
        (first_name, last_name, date_of_birth, major, personal_number, grades_json)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        student.first_name,
        student.last_name,
        student.date_of_birth,
        student.major,
        student.personal_number,
        json.dumps(student.grade)
    ))
    conn.commit()
    conn.close()


def get_students():
    conn = Database.get_db_connection()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return students


def delete_student(student_id):
    conn = Database.get_db_connection()
    conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()


def update_student(student,  id):
    conn = Database.get_db_connection()
    conn.execute("""
        UPDATE students
        SET first_name = ?, last_name = ?, major = ?, grades_json = ?
        WHERE id = ?
    """, (student.first_name, student.last_name, student.major, json.dumps(student.grade)
, id))

    conn.commit()
    conn.close()
