import pandas as pd
import random
from datetime import datetime, timedelta


# generation of dim_department table
departments = [
    {"department_id": 1, "department_name": "CSE"},
    {"department_id": 2, "department_name": "ECE"},
    {"department_id": 3, "department_name": "DSAI"}
]

df_department = pd.DataFrame(departments)
df_department.to_csv("E:/student_performance-dw/data/raw/dim_department.csv", index=False)

print("Dim_Department created")


# genertaion of dim_semester table
semesters = []
semester_id = 1

start_year = 2021   # admission year
num_semesters = 8

for sem in range(1, num_semesters + 1):

    academic_year = start_year + (sem - 1) // 2

    semesters.append({
        "semester_id": semester_id,
        "semester_number": sem,
        "academic_year": academic_year
    })

    semester_id += 1

df_semester = pd.DataFrame(semesters)
df_semester.to_csv("E:/student_performance-dw/data/raw/dim_semester.csv", index=False)

print("Dim_Semester with 8 semesters created")


# geenration of dim_subject table
subjects = []
subject_id = 1

subject_plan = {
    "CSE": {
        1: ["Programming", "Maths", "Physics"],
        2: ["DSA", "OOP", "Digital Logic"],
        3: ["DBMS", "OS", "COA"],
        4: ["CN", "SE", "TOC"],
        5: ["AI", "ML", "Compiler"],
        6: ["Cloud", "Big Data", "DevOps"],
        7: ["Elective 1", "Elective 2"],
        8: ["Project", "Seminar"]
    },
    "ECE": {
        1: ["Basic Electronics", "Maths", "Chemistry"],
        2: ["Signals", "Networks", "Digital Circuits"],
        3: ["VLSI", "Control Systems", "EMFT"],
        4: ["Embedded", "DSP", "Analog Comm"],
        5: ["IoT", "Robotics", "Sensors"],
        6: ["Wireless Comm", "Microcontrollers"],
        7: ["Elective 1", "Elective 2"],
        8: ["Project", "Seminar"]
    },
    "DS": {
        1: ["Maths", "Python", "Statistics"],
        2: ["Data Structures", "Probability", "R"],
        3: ["ML", "DBMS", "Data Wrangling"],
        4: ["Deep Learning", "Big Data", "Visualization"],
        5: ["NLP", "Time Series", "MLOps"],
        6: ["Advanced ML", "Cloud Analytics"],
        7: ["Elective 1", "Elective 2"],
        8: ["Project", "Seminar"]
    },
    "AI": {
        1: ["Maths", "Programming", "Logic"],
        2: ["Linear Algebra", "Probability", "Python"],
        3: ["AI Basics", "ML", "Search Algorithms"],
        4: ["Deep Learning", "CV", "NLP"],
        5: ["RL", "Explainable AI", "Ethics"],
        6: ["Advanced DL", "AI Systems"],
        7: ["Elective 1", "Elective 2"],
        8: ["Project", "Seminar"]
    }
}

dept_lookup = {
    "CSE": 1,
    "ECE": 2,
    "DS": 3,
    "AI": 4
}

for dept, sem_map in subject_plan.items():
    for sem, sub_list in sem_map.items():
        for sub in sub_list:
            subjects.append({
                "subject_id": subject_id,
                "subject_name": sub,
                "department_id": dept_lookup[dept],
                "semester_number": sem,
                "credits": random.choice([3, 4])
            })
            subject_id += 1

df_subject = pd.DataFrame(subjects)
df_subject.to_csv("E:/student_performance-dw/data/raw/dim_subject.csv", index=False)

print("Dim_Subject (department + semester wise) created")


# generation of dim_time table 
import pandas as pd
from datetime import date

times = []
time_id = 1

start_year = 2021      # admission year
num_semesters = 8

for sem in range(1, num_semesters + 1):

    academic_year = start_year + (sem - 1) // 2

    # Odd semesters → May exams
    if sem % 2 == 1:
        exam_month = 5
        exam_day = 15
    # Even semesters → November exams
    else:
        exam_month = 11
        exam_day = 15

    exam_date = date(academic_year, exam_month, exam_day)

    times.append({
        "time_id": time_id,
        "exam_date": exam_date,
        "month": exam_month,
        "year": academic_year
    })

    time_id += 1

df_time = pd.DataFrame(times)
df_time.to_csv("E:/student_performance-dw/data/raw/Dim_Time.csv", index=False)

print("Dim_Time (4 years, 8 semesters) created")



# generation of dim_student table
students = []
num_students = 500

first_names = [
    "Aarav", "Rahul", "Amit", "Suresh", "Rohan",
    "Priya", "Ananya", "Neha", "Pooja", "Kavya",
    "Vikram", "Arjun", "Karan", "Nikhil", "Manish"
]

last_names = [
    "Sharma", "Verma", "Gupta", "Patel", "Singh",
    "Kumar", "Mehta", "Iyer", "Reddy", "Das"
]

for student_id in range(1, num_students + 1):
    full_name = f"{random.choice(first_names)} {random.choice(last_names)}"

    students.append({
        "student_id": student_id,            # UNIQUE
        "student_name": full_name,            # CAN REPEAT
        "gender": random.choice(["Male", "Female"]),
        "department_id": random.randint(1, 4),
        "admission_year": random.choice([2022, 2023])
    })

df_student = pd.DataFrame(students)
df_student.to_csv("E:/student_performance-dw/data/raw/dim_student.csv", index=False)

print("Dim_Student with realistic names created")


# generation of fact_student_performance table
fact_records = []

for _, student in df_student.iterrows():
    for _, semester in df_semester.iterrows():
        
        sem_subjects = df_subject[
            (df_subject["department_id"] == student["department_id"]) &
            (df_subject["semester_number"] == semester["semester_number"])
        ]

        for _, subject in sem_subjects.iterrows():
            attendance = random.randint(60, 100)

            if attendance >= 90:
                marks = random.randint(70, 100)
            elif attendance >= 75:
                marks = random.randint(50, 80)
            else:
                marks = random.randint(30, 65)

            fact_records.append({
                "student_id": student["student_id"],
                "subject_id": subject["subject_id"],
                "semester_id": semester["semester_id"],
                "time_id": semester["semester_id"],
                "attendance_percentage": attendance,
                "marks": marks,
                "pass_fail": "Pass" if marks >= 40 else "Fail"
            })

df_fact = pd.DataFrame(fact_records)
df_fact.to_csv("E:/student_performance-dw/data/raw/Fact_Student_Performance.csv", index=False)

print("Fact_Student_Performance created")
