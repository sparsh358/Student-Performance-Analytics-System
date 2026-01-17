-- department wise avg marks 

CREATE OR REPLACE VIEW vw_department_avg_marks AS
SELECT d.department_name,
       ROUND(AVG(f.marks), 2) AS avg_marks
FROM Fact_Student_Performance f
JOIN Dim_Student s ON f.student_id = s.student_id
JOIN Dim_Department d ON s.department_id = d.department_id
GROUP BY d.department_name;


-- smemester wise performance trend

CREATE OR REPLACE VIEW vw_semester_performance AS
SELECT se.semester_number,
       ROUND(AVG(f.marks), 2) AS avg_marks
FROM Fact_Student_Performance f
JOIN Dim_Semester se ON f.semester_id = se.semester_id
GROUP BY se.semester_number
ORDER BY se.semester_number;


-- Attendance vs Marks Relationship

CREATE OR REPLACE VIEW vw_attendance_vs_marks AS
SELECT attendance_percentage,
       ROUND(AVG(marks), 2) AS avg_marks
FROM Fact_Student_Performance
GROUP BY attendance_percentage
ORDER BY attendance_percentage;

-- Pass / Fail Statistics

CREATE OR REPLACE VIEW vw_pass_fail_stats AS
SELECT pass_fail,
       COUNT(*) AS count
FROM Fact_Student_Performance
GROUP BY pass_fail;


-- Subject Difficulty (Lowest Average Marks)

CREATE OR REPLACE VIEW vw_subject_difficulty AS
SELECT sub.subject_name,
       ROUND(AVG(f.marks), 2) AS avg_marks
FROM Fact_Student_Performance f
JOIN Dim_Subject sub ON f.subject_id = sub.subject_id
GROUP BY sub.subject_name
ORDER BY avg_marks ASC;