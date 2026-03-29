import matplotlib.pyplot as plt
from backend.data_access import get_student_semester_performance
from visualizations.theme import ACCENT, ACCENT_SOFT, DANGER, SUCCESS, SUBTEXT, TEXT, apply_dark_theme, finish_figure

# semster wise trend 

def plot_student_semester_trend(student_id):
    df = get_student_semester_performance(student_id)

    fig, ax = plt.subplots(figsize=(9, 5.5))

    ax.plot(
        df["semester_number"],
        df["avg_marks"],
        marker="o",
        linewidth=2.8,
        color=ACCENT,
        markerfacecolor=ACCENT_SOFT,
        markeredgecolor=ACCENT
    )

    ax.set_xlabel("Semester")
    ax.set_ylabel("Average Marks")
    ax.set_xticks(df["semester_number"])
    apply_dark_theme(ax, f"Semester-wise Performance: Student {student_id}")

    for x_value, y_value in zip(df["semester_number"], df["avg_marks"]):
        ax.text(x_value, y_value + 0.8, f"{y_value:.1f}", color=SUBTEXT, ha="center")

    return finish_figure(fig)

# students attendance vs marks

from backend.data_access import get_student_attendance_vs_marks


def plot_student_attendance_vs_marks(student_id):
    df = get_student_attendance_vs_marks(student_id)

    fig, ax = plt.subplots(figsize=(9, 5.5))

    ax.scatter(
        df["attendance_percentage"],
        df["avg_marks"],
        color=ACCENT,
        edgecolors=ACCENT_SOFT,
        alpha=0.85,
        s=95,
        linewidth=1
    )

    ax.set_xlabel("Attendance Percentage")
    ax.set_ylabel("Average Marks")
    apply_dark_theme(ax, f"Attendance vs Marks: Student {student_id}")

    return finish_figure(fig)

# pass fail trends for individual students

from backend.data_access import get_student_pass_fail_trend


def plot_student_pass_fail(student_id):
    df = get_student_pass_fail_trend(student_id)

    fig, ax = plt.subplots(figsize=(8, 5.2))
    passed_total = df["passed"].sum()
    failed_total = df["failed"].sum()

    ax.bar(["Passed", "Failed"], [passed_total, failed_total], color=[SUCCESS, DANGER], width=0.55)
    ax.set_ylabel("Number of Subjects")
    apply_dark_theme(ax, f"Pass / Fail Summary: Student {student_id}")

    for index, value in enumerate([passed_total, failed_total]):
        ax.text(index, value + 0.2, str(value), color=SUBTEXT, ha="center")

    return finish_figure(fig)

import matplotlib.pyplot as plt


def plot_student_pass_fail_donut(summary):
    passed = summary["passed_subjects"]
    failed = summary["failed_subjects"]

    fig, ax = plt.subplots(figsize=(6.5, 6.5))

    ax.pie(
        [passed, failed],
        labels=["Passed", "Failed"],
        autopct="%1.1f%%",
        startangle=90,
        colors=[SUCCESS, DANGER],
        wedgeprops={"width": 0.4, "edgecolor": "#09090b", "linewidth": 2},
        textprops={"color": TEXT}
    )

    fig.patch.set_facecolor("#09090b")
    ax.set_facecolor("#101014")
    ax.set_title("Pass vs Fail Overview", color=TEXT, fontsize=15, pad=14, weight="bold")

    return finish_figure(fig)

# weak subjects visualization

from backend.data_access import get_student_weak_subjects

def plot_student_weak_subjects(student_id):
    df = get_student_weak_subjects(student_id)
    
    if df.empty:
        # If no weak subjects, show a simple message
        fig, ax = plt.subplots(figsize=(10, 4))
        fig.patch.set_facecolor("#09090b")
        ax.set_facecolor("#101014")
        ax.text(0.5, 0.5, "No weak subjects found.\nYou are holding the line well.",
                ha='center', va='center', fontsize=15, color=SUCCESS, weight='bold')
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')
        return finish_figure(fig)
    
    fig, ax = plt.subplots(figsize=(10, max(6, 0.5 * len(df))))
    
    # Sort by marks ascending (lowest first)
    df_sorted = df.sort_values('avg_marks')
    
    # Create horizontal bar chart
    bars = ax.barh(df_sorted['subject_name'], df_sorted['avg_marks'], color=DANGER, alpha=0.8)
    
    # Add a threshold line at 50%
    ax.axvline(x=50, color=ACCENT, linestyle='--', linewidth=2, label='Passing Threshold (50%)')
    
    # Color bars red if below 50, yellow if 50-60
    for i, (idx, row) in enumerate(df_sorted.iterrows()):
        if row['avg_marks'] < 50:
            bars[i].set_color(DANGER)
        else:
            bars[i].set_color('#ffad5b')
    
    ax.set_xlabel('Average Marks (%)')
    ax.set_xlim(0, 100)
    apply_dark_theme(ax, f'Weak Subjects: Student {student_id}')
    legend = ax.legend()
    for text in legend.get_texts():
        text.set_color(SUBTEXT)
    
    return finish_figure(fig)


