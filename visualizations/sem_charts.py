import matplotlib.pyplot as plt
from backend.data_access import get_semester_performance


def plot_semester_performance_trend():
    df = get_semester_performance()

    fig, ax = plt.subplots()

    ax.plot(
        df["semester_number"],
        df["avg_marks"],
        marker="o",
        linewidth=2
    )

    ax.set_xlabel("Semester")
    ax.set_ylabel("Average Marks")
    ax.set_title("Semester-wise Performance Trend")

    ax.set_xticks(df["semester_number"])
    ax.grid(True, linestyle="--", alpha=0.6)

    return fig


# for the attendance vs marks(average) chart
import matplotlib.pyplot as plt
from backend.data_access import get_attendance_vs_marks


def plot_cumulative_attendance_vs_marks():
    df = get_attendance_vs_marks()

    fig, ax = plt.subplots()

    ax.scatter(
        df["attendance_percentage"],
        df["avg_marks"],
        alpha=0.7
    )

    ax.set_xlabel("Attendance Percentage")
    ax.set_ylabel("Average Marks")
    ax.set_title("Cumulative Attendance vs Average Marks")

    ax.grid(True, linestyle="--", alpha=0.5)

    return fig
