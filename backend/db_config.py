import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sparsh123@",
        database="student_performance_dw"
    )
