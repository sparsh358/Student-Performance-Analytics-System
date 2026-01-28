import matplotlib.pyplot as plt
from backend.data_access import get_department_avg_marks


def plot_department_avg_marks_dotplot():
    df = get_department_avg_marks()

    fig, ax = plt.subplots()

    ax.scatter(df["avg_marks"], df["department_name"])

    ax.set_xlabel("Average Marks")
    ax.set_ylabel("Department")
    ax.set_title("Department-wise Average Marks (Dot Plot)")

    ax.grid(True, axis="x", linestyle="--", alpha=0.6)

    return fig
