CREATE OR REPLACE VIEW vw_department_avg_marks AS
SELECT d.department_name,
       ROUND(AVG(f.marks), 2) AS avg_marks
FROM Fact_Student_Performance f
JOIN Dim_Student s ON f.student_id = s.student_id
JOIN Dim_Department d ON s.department_id = d.department_id
GROUP BY d.department_name;
