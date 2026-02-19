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




