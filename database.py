import sqlite3

# Connect database
conn = sqlite3.connect(
    "students.db",
    check_same_thread=False
)

cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    roll TEXT,
    department TEXT,
    marks INTEGER,
    attendance INTEGER
)
""")

conn.commit()

# Add student
def add_student(name, roll, department, marks, attendance):

    cursor.execute(
        """
        INSERT INTO students
        (name, roll, department, marks, attendance)
        VALUES (?, ?, ?, ?, ?)
        """,
        (name, roll, department, marks, attendance)
    )

    conn.commit()

# View students
def view_students():

    cursor.execute("SELECT * FROM students")

    data = cursor.fetchall()

    return data

# ---------------- CLOSE CONNECTION ---------------- #

def close_connection():

    conn.close()

# Search student
def search_student(keyword):

    cursor.execute(
        """
        SELECT * FROM students
        WHERE name LIKE ?
        OR roll LIKE ?
        """,
        (f"%{keyword}%", f"%{keyword}%")
    )

    data = cursor.fetchall()

    return data

# ---------------- DELETE STUDENT ---------------- #

def delete_student(student_id):

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()

# ---------------- CLOSE CONNECTION ---------------- #

def close_connection():

    conn.close()
# Update student
def update_student(
    student_id,
    name,
    roll,
    department,
    marks,
    attendance
):

    cursor.execute(
        """
        UPDATE students
        SET
            name = ?,
            roll = ?,
            department = ?,
            marks = ?,
            attendance = ?
        WHERE id = ?
        """,
        (
            name,
            roll,
            department,
            marks,
            attendance,
            student_id
        )
    )

    conn.commit()