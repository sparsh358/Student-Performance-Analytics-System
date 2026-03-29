import matplotlib.pyplot as plt
import numpy as np
from backend.data_access import get_semester_performance
from visualizations.theme import ACCENT, ACCENT_SOFT, SUBTEXT, apply_dark_theme, finish_figure


def plot_semester_performance_trend():
    df = get_semester_performance()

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
    apply_dark_theme(ax, "Semester-wise Performance Trend")
    ax.fill_between(df["semester_number"], df["avg_marks"], color=ACCENT, alpha=0.12)

    for x_value, y_value in zip(df["semester_number"], df["avg_marks"]):
        ax.text(x_value, y_value + 0.8, f"{y_value:.1f}", color=SUBTEXT, ha="center")

    return finish_figure(fig)


# for the attendance vs marks(average) chart
import matplotlib.pyplot as plt
from backend.data_access import get_attendance_vs_marks, get_pass_fail_stats


def plot_cumulative_attendance_vs_marks():
    df = get_attendance_vs_marks()

    fig, ax = plt.subplots(figsize=(9, 5.5))

    ax.scatter(
        df["attendance_percentage"],
        df["avg_marks"],
        alpha=0.85,
        s=90,
        color=ACCENT,
        edgecolors=ACCENT_SOFT,
        linewidth=1
    )

    ax.set_xlabel("Attendance Percentage")
    ax.set_ylabel("Average Marks")
    apply_dark_theme(ax, "Attendance vs Average Marks")

    if len(df) > 1:
        coefficients = np.polyfit(df["attendance_percentage"], df["avg_marks"], 1)
        x_line = np.linspace(df["attendance_percentage"].min(), df["attendance_percentage"].max(), 100)
        y_line = coefficients[0] * x_line + coefficients[1]
        ax.plot(x_line, y_line, color="#77d6aa", linewidth=2.2, alpha=0.95)

    return finish_figure(fig)


def plot_pass_fail_stats():
    df = get_pass_fail_stats()

    fig, ax = plt.subplots(figsize=(7.5, 5.8))
    colors = ["#77d6aa" if value.lower() == "pass" else "#ff7d7d" for value in df["pass_fail"]]
    total = df["count"].sum()

    ax.pie(
        df["count"],
        labels=df["pass_fail"],
        autopct=lambda pct: f"{pct:.1f}%",
        startangle=90,
        colors=colors,
        wedgeprops={"width": 0.42, "edgecolor": "#09090b", "linewidth": 2},
        textprops={"color": "#f6f1e8", "fontsize": 11}
    )
    fig.patch.set_facecolor("#09090b")
    ax.set_facecolor("#101014")
    ax.set_title("Overall Pass vs Fail Balance", color="#f6f1e8", fontsize=15, pad=14, weight="bold")
    ax.text(0, 0, f"{int(total)}\nRecords", ha="center", va="center", color=SUBTEXT, fontsize=12, weight="bold")

    return finish_figure(fig)
