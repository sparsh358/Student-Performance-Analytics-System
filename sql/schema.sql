-- Create database
CREATE DATABASE IF NOT EXISTS student_performance_dw;
USE student_performance_dw;

-- =========================
-- Dimension Tables
-- =========================

CREATE TABLE IF NOT EXISTS dim_department (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS dim_semester (
    semester_id INT PRIMARY KEY,
    semester_number INT,
    academic_year INT
);

CREATE TABLE IF NOT EXISTS dim_student (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(100),
    gender VARCHAR(10),
    department_id INT,
    admission_year INT,
    FOREIGN KEY (department_id)
        REFERENCES Dim_Department(department_id)
);

CREATE TABLE IF NOT EXISTS dim_subject (
    subject_id INT PRIMARY KEY,
    subject_name VARCHAR(100),
    department_id INT,
    semester_number INT,
    credits INT,
    FOREIGN KEY (department_id)
        REFERENCES Dim_Department(department_id)
);

CREATE TABLE IF NOT EXISTS dim_time (
    time_id INT PRIMARY KEY,
    exam_date DATE,
    month INT,
    year INT
);

-- =========================
-- Fact Table
-- =========================

CREATE TABLE IF NOT EXISTS fact_student_performance (
    student_id INT,
    subject_id INT,
    semester_id INT,
    time_id INT,
    attendance_percentage INT,
    marks INT,
    pass_fail VARCHAR(10),

    FOREIGN KEY (student_id)
        REFERENCES Dim_Student(student_id),
    FOREIGN KEY (subject_id)
        REFERENCES Dim_Subject(subject_id),
    FOREIGN KEY (semester_id)
        REFERENCES Dim_Semester(semester_id),
    FOREIGN KEY (time_id)
        REFERENCES Dim_Time(time_id)
);
