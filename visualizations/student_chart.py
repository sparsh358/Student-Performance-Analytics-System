import matplotlib.pyplot as plt
from backend.data_access import get_student_semester_performance

# semster wise trend 

def plot_student_semester_trend(student_id):
    df = get_student_semester_performance(student_id)

    fig, ax = plt.subplots()

    ax.plot(
        df["semester_number"],
        df["avg_marks"],
        marker="o",
        linewidth=2,
        color="green"
    )

    ax.set_xlabel("Semester")
    ax.set_ylabel("Average Marks")
    ax.set_title(f"Semester-wise Performance (Student {student_id})")

    ax.set_xticks(df["semester_number"])
    ax.grid(True, linestyle="--", alpha=0.5)

    return fig

# students attendance vs marks

from backend.data_access import get_student_attendance_vs_marks


def plot_student_attendance_vs_marks(student_id):
    df = get_student_attendance_vs_marks(student_id)

    fig, ax = plt.subplots()

    ax.scatter(
        df["attendance_percentage"],
        df["avg_marks"],
        color="green",
        alpha=0.7
    )

    ax.set_xlabel("Attendance Percentage")
    ax.set_ylabel("Average Marks")
    ax.set_title(f"Attendance vs Marks (Student {student_id})")

    ax.grid(True, linestyle="--", alpha=0.5)

    return fig

# pass fail trends for individual students

from backend.data_access import get_student_pass_fail_trend


def plot_student_pass_fail(student_id):
    df = get_student_pass_fail_trend(student_id)

    fig, ax = plt.subplots()

    ax.bar(
        ["Passed", "Failed"],
        [df["passed"].sum(), df["failed"].sum()],
        color=["green", "lightgreen"]
    )

    ax.set_title(f"Pass / Fail Summary (Student {student_id})")
    ax.set_ylabel("Number of Subjects")

    return fig

import matplotlib.pyplot as plt


def plot_student_pass_fail_donut(summary):
    passed = summary["passed_subjects"]
    failed = summary["failed_subjects"]

    fig, ax = plt.subplots()

    ax.pie(
        [passed, failed],
        labels=["Passed", "Failed"],
        autopct="%1.1f%%",
        startangle=90,
        colors=["green", "lightgreen"],
        wedgeprops={"width": 0.4}
    )

    ax.set_title("Pass vs Fail Overview")

    return fig

# weak subjects visualization

from backend.data_access import get_student_weak_subjects

def plot_student_weak_subjects(student_id):
    df = get_student_weak_subjects(student_id)
    
    if df.empty:
        # If no weak subjects, show a simple message
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.text(0.5, 0.5, "No Weak Subjects Found!\n\nYou're doing great in all subjects!", 
                ha='center', va='center', fontsize=14, color='green', weight='bold')
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')
        return fig
    
    fig, ax = plt.subplots(figsize=(10, max(6, 0.5 * len(df))))
    
    # Sort by marks ascending (lowest first)
    df_sorted = df.sort_values('avg_marks')
    
    # Create horizontal bar chart
    bars = ax.barh(df_sorted['subject_name'], df_sorted['avg_marks'], color='red', alpha=0.7)
    
    # Add a threshold line at 50%
    ax.axvline(x=50, color='orange', linestyle='--', linewidth=2, label='Passing Threshold (50%)')
    
    # Color bars red if below 50, yellow if 50-60
    for i, (idx, row) in enumerate(df_sorted.iterrows()):
        if row['avg_marks'] < 50:
            bars[i].set_color('#dc2626')  # Dark red
        else:
            bars[i].set_color('#f97316')  # Orange
    
    ax.set_xlabel('Average Marks (%)')
    ax.set_title(f'Weak Subjects - Below 50% (Student {student_id})')
    ax.set_xlim(0, 100)
    ax.legend()
    ax.grid(True, axis='x', alpha=0.3)
    
    return fig


