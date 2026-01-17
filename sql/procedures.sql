-- Students marks trend semester wise

DELIMITER $$

CREATE PROCEDURE sp_student_semester_performance(IN p_student_id INT)
BEGIN
    SELECT se.semester_number,
           ROUND(AVG(f.marks), 2) AS avg_marks
    FROM Fact_Student_Performance f
    JOIN Dim_Semester se ON f.semester_id = se.semester_id
    WHERE f.student_id = p_student_id
    GROUP BY se.semester_number
    ORDER BY se.semester_number;
END $$

DELIMITER ;

-- what is my overall summary 

DELIMITER $$

CREATE PROCEDURE sp_student_overall_summary(IN p_student_id INT)
BEGIN
    SELECT 
        COUNT(DISTINCT subject_id) AS total_subjects,
        ROUND(AVG(marks), 2) AS overall_avg_marks,
        ROUND(AVG(attendance_percentage), 2) AS avg_attendance,
        SUM(CASE WHEN pass_fail = 'Pass' THEN 1 ELSE 0 END) AS passed_subjects,
        SUM(CASE WHEN pass_fail = 'Fail' THEN 1 ELSE 0 END) AS failed_subjects
    FROM Fact_Student_Performance
    WHERE student_id = p_student_id;
END $$

DELIMITER ;
 

-- students weak subjects 

DELIMITER $$

CREATE PROCEDURE sp_student_weak_subjects(IN p_student_id INT)
BEGIN
    SELECT sub.subject_name,
           ROUND(AVG(f.marks), 2) AS avg_marks
    FROM Fact_Student_Performance f
    JOIN Dim_Subject sub ON f.subject_id = sub.subject_id
    WHERE f.student_id = p_student_id
    GROUP BY sub.subject_name
    HAVING AVG(f.marks) < 50
    ORDER BY avg_marks ASC;
END $$

DELIMITER ;

-- Student fail pass trend

DELIMITER $$

CREATE PROCEDURE sp_student_pass_fail_trend(IN p_student_id INT)
BEGIN
    SELECT se.semester_number,
           SUM(CASE WHEN f.pass_fail = 'Pass' THEN 1 ELSE 0 END) AS passed,
           SUM(CASE WHEN f.pass_fail = 'Fail' THEN 1 ELSE 0 END) AS failed
    FROM Fact_Student_Performance f
    JOIN Dim_Semester se ON f.semester_id = se.semester_id
    WHERE f.student_id = p_student_id
    GROUP BY se.semester_number
    ORDER BY se.semester_number;
END $$

DELIMITER ;


-- students marks vs attendance 

DELIMITER $$

CREATE PROCEDURE sp_student_attendance_vs_marks(IN p_student_id INT)
BEGIN
    SELECT 
        attendance_percentage,
        ROUND(AVG(marks), 2) AS avg_marks
    FROM Fact_Student_Performance
    WHERE student_id = p_student_id
    GROUP BY attendance_percentage
    ORDER BY attendance_percentage;
END $$

DELIMITER ;


