
import sqlite3
from pathlib import Path
from datetime import datetime, date


# --------------------------------
# DATABASE CONFIGURATION
# --------------------------------

BASE = Path(__file__).resolve().parent

DATA = BASE / "data"

DB = DATA / "classattend.db"

ID_DIR = DATA / "student_ids"

FACE_DIR = DATA / "face_references"


# --------------------------------
# INITIALIZE DATABASE
# --------------------------------

def initialize_database():

    ID_DIR.mkdir(parents=True, exist_ok=True)
    FACE_DIR.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id TEXT PRIMARY KEY,
                full_name TEXT NOT NULL,
                reg_no TEXT NOT NULL UNIQUE,
                id_card_path TEXT NOT NULL,
                face_reference_path TEXT,
                consent_recorded_at TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                session_date TEXT NOT NULL,
                session_name TEXT NOT NULL,
                marked_at TEXT NOT NULL,
                method TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Present',
                FOREIGN KEY(student_id) REFERENCES students(student_id),
                UNIQUE(student_id, session_date, session_name)
            )
        """)


# --------------------------------
# ADD STUDENT
# --------------------------------

def add_student(full_name, reg_no, id_card_file, face_file=None):

    safe = "".join(
        c for c in reg_no if c.isalnum() or c in "-_"
    )

    if not safe:
        raise ValueError("Invalid registration number.")

    sid = "STU-" + safe

    ext = id_card_file.name.rsplit(".", 1)[-1].lower()

    id_path = ID_DIR / f"{sid}_id.{ext}"

    face_path = None

    with sqlite3.connect(DB) as conn:

        existing = conn.execute(
            "SELECT 1 FROM students WHERE reg_no = ?",
            (reg_no,)
        ).fetchone()

        if existing:
            raise ValueError(
                "This registration number is already enrolled."
            )

        id_path.write_bytes(id_card_file.getvalue())

        if face_file is not None:

            fext = face_file.name.rsplit(".", 1)[-1].lower()

            face_path = FACE_DIR / f"{sid}_face.{fext}"

            face_path.write_bytes(face_file.getvalue())

        conn.execute("""
            INSERT INTO students (
                student_id,
                full_name,
                reg_no,
                id_card_path,
                face_reference_path,
                consent_recorded_at
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            sid,
            full_name,
            reg_no,
            str(id_path),
            str(face_path) if face_path else None,
            datetime.now().isoformat(timespec="seconds")
        ))

    return sid


# --------------------------------
# GET ALL STUDENTS
# --------------------------------

def get_students():

    with sqlite3.connect(DB) as conn:

        rows = conn.execute("""
            SELECT
                student_id,
                full_name,
                reg_no,
                CASE
                    WHEN face_reference_path IS NULL
                    THEN 'Not enrolled'
                    ELSE 'Provided'
                END
            FROM students
            ORDER BY full_name
        """).fetchall()

    return [
        {
            "Student ID": row[0],
            "Name": row[1],
            "Registration No.": row[2],
            "Face reference": row[3]
        }
        for row in rows
    ]


# --------------------------------
# FIND STUDENT BY REGISTRATION NO.
# --------------------------------

def find_student_by_reg(reg_no):

    with sqlite3.connect(DB) as conn:

        row = conn.execute("""
            SELECT student_id, full_name, reg_no
            FROM students
            WHERE UPPER(reg_no) = UPPER(?)
        """, (reg_no.strip(),)).fetchone()

    if row is None:
        return None

    return {
        "student_id": row[0],
        "full_name": row[1],
        "reg_no": row[2]
    }


# --------------------------------
# MARK ATTENDANCE
# --------------------------------

def mark_attendance(student_id, session_name, method):

    today = date.today().isoformat()

    current_time = datetime.now().isoformat(
        timespec="seconds"
    )

    if not session_name.strip():
        raise ValueError("Session name cannot be empty.")

    try:

        with sqlite3.connect(DB) as conn:

            conn.execute("""
                INSERT INTO attendance (
                    student_id,
                    session_date,
                    session_name,
                    marked_at,
                    method,
                    status
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                student_id,
                today,
                session_name.strip(),
                current_time,
                method,
                "Present"
            ))

    except sqlite3.IntegrityError:

        raise ValueError(
            "This student is already marked present "
            "for this session today."
        )


# --------------------------------
# GET ATTENDANCE RECORDS
# --------------------------------

def get_attendance():

    with sqlite3.connect(DB) as conn:

        rows = conn.execute("""
            SELECT
                a.session_date,
                a.session_name,
                s.full_name,
                s.reg_no,
                a.marked_at,
                a.method,
                a.status
            FROM attendance a
            JOIN students s
            ON a.student_id = s.student_id
            ORDER BY a.marked_at DESC
        """).fetchall()

    return [
        {
            "Date": row[0],
            "Session": row[1],
            "Student": row[2],
            "Registration No.": row[3],
            "Time": row[4],
            "Method": row[5],
            "Status": row[6]
        }
        for row in rows
    ]
