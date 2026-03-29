import pandas as pd
from backend.db_config import get_connection


# global queries

def get_department_avg_marks():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM vw_department_avg_marks", conn)
    conn.close()
    return df

def get_semester_performance():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM vw_semester_performance", conn)
    conn.close()
    return df


def get_attendance_vs_marks():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM vw_attendance_vs_marks", conn)
    conn.close()
    return df


def get_pass_fail_stats():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM vw_pass_fail_stats", conn)
    conn.close()
    return df


def get_subject_difficulty():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM vw_subject_difficulty", conn)
    conn.close()
    return df


def get_departments():
    conn = get_connection()
    df = pd.read_sql(
        "SELECT department_id, department_name FROM dim_department ORDER BY department_name",
        conn
    )
    conn.close()
    return df


def get_semesters():
    conn = get_connection()
    df = pd.read_sql(
        "SELECT semester_id, semester_number, academic_year FROM dim_semester ORDER BY semester_number",
        conn
    )
    conn.close()
    return df


def get_time_entries():
    conn = get_connection()
    df = pd.read_sql(
        "SELECT time_id, exam_date, month, year FROM dim_time ORDER BY year, month",
        conn
    )
    conn.close()
    return df


def get_subjects():
    conn = get_connection()
    df = pd.read_sql(
        """
        SELECT subject_id, subject_name, department_id, semester_number
        FROM dim_subject
        ORDER BY subject_name
        """,
        conn
    )
    conn.close()
    return df


def student_exists(student_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT 1 FROM dim_student WHERE student_id = %s LIMIT 1",
        (student_id,)
    )
    exists = cursor.fetchone() is not None
    cursor.close()
    conn.close()
    return exists


def get_next_student_id():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COALESCE(MAX(student_id), 0) + 1 FROM dim_student")
    next_id = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return next_id


def create_student(student_id, student_name, gender, department_id, admission_year):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO dim_student (
            student_id,
            student_name,
            gender,
            department_id,
            admission_year
        ) VALUES (%s, %s, %s, %s, %s)
        """,
        (student_id, student_name, gender, department_id, admission_year)
    )
    conn.commit()
    cursor.close()
    conn.close()


def add_student_performance_record(
    student_id,
    subject_id,
    semester_id,
    time_id,
    attendance_percentage,
    marks
):
    conn = get_connection()
    cursor = conn.cursor()
    pass_fail = "Pass" if marks >= 40 else "Fail"
    cursor.execute(
        """
        INSERT INTO fact_student_performance (
            student_id,
            subject_id,
            semester_id,
            time_id,
            attendance_percentage,
            marks,
            pass_fail
        ) VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        (
            student_id,
            subject_id,
            semester_id,
            time_id,
            attendance_percentage,
            marks,
            pass_fail
        )
    )
    conn.commit()
    cursor.close()
    conn.close()

# student specific queries 

def get_student_semester_performance(student_id):
    conn = get_connection()
    df = pd.read_sql(f"CALL sp_student_semester_performance({student_id})", conn)
    conn.close()
    return df

def get_student_overall_summary(student_id):
    conn = get_connection()
    df = pd.read_sql(f"CALL sp_student_overall_summary({student_id})", conn)
    conn.close()
    if df.empty:
        return {
            'total_subjects': 0,
            'overall_avg_marks': 0,
            'avg_attendance': 0,
            'passed_subjects': 0,
            'failed_subjects': 0
        }
    return df.iloc[0].to_dict()


def get_student_weak_subjects(student_id):
    conn = get_connection()
    df = pd.read_sql(f"CALL sp_student_weak_subjects({student_id})", conn)
    conn.close()
    return df


def get_student_pass_fail_trend(student_id):
    conn = get_connection()
    df = pd.read_sql(f"CALL sp_student_pass_fail_trend({student_id})", conn)
    conn.close()
    return df


def get_student_attendance_vs_marks(student_id):
    conn = get_connection()
    df = pd.read_sql(f"CALL sp_student_attendance_vs_marks({student_id})", conn)
    conn.close()
    return df 




