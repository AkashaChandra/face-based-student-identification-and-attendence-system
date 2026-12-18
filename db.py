
import sqlite3
import os
from datetime import datetime

# Always use the database in this project's folder
BASE_PATH = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_PATH, "attendance.db")


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            date TEXT,
            time TEXT,
            status TEXT,
            FOREIGN KEY(student_id) REFERENCES students(student_id),
            UNIQUE(student_id, date)
        )
    """)

    conn.commit()
    conn.close()


def add_student(student_id, name):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO students (student_id, name)
        VALUES (?, ?)
    """, (student_id, name))

    conn.commit()
    conn.close()


def get_student_name(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name FROM students WHERE student_id = ?",
        (student_id,)
    )

    result = cursor.fetchone()
    conn.close()

    return result[0] if result else None


def mark_attendance(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    try:
        cursor.execute("""
            INSERT INTO attendance
            (student_id, date, time, status)
            VALUES (?, ?, ?, ?)
        """, (student_id, date, time, "Present"))

        conn.commit()
        message = "Attendance marked successfully!"

    except sqlite3.IntegrityError:
        message = "Attendance already marked today!"

    finally:
        conn.close()

    return message


def show_attendance():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT students.name,
               students.student_id,
               attendance.date,
               attendance.time,
               attendance.status
        FROM attendance
        INNER JOIN students
        ON students.student_id = attendance.student_id
        ORDER BY attendance.date DESC, attendance.time DESC
    """)

    records = cursor.fetchall()
    conn.close()

    print("\n========== ATTENDANCE RECORDS ==========")

    if not records:
        print("No attendance records found.")
        print("Please register a student and start attendance.")
    else:
        for record in records:
            print("----------------------------------------")
            print("Name   :", record[0])
            print("ID     :", record[1])
            print("Date   :", record[2])
            print("Time   :", record[3])
            print("Status :", record[4])

    print("========================================\n")


if __name__ == "__main__":
    create_tables()
    show_attendance()
