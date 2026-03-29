import matplotlib.pyplot as plt
from backend.data_access import get_department_avg_marks
from visualizations.theme import ACCENT, ACCENT_SOFT, SUBTEXT, apply_dark_theme, finish_figure


def plot_department_avg_marks_dotplot():
    df = get_department_avg_marks().sort_values("avg_marks", ascending=True)

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.hlines(df["department_name"], 0, df["avg_marks"], color="#4a3e22", linewidth=3, alpha=0.85)
    ax.scatter(df["avg_marks"], df["department_name"], s=220, color=ACCENT, edgecolor=ACCENT_SOFT, linewidth=1.8, zorder=3)

    ax.set_xlabel("Average Marks")
    ax.set_ylabel("Department")
    apply_dark_theme(ax, "Department Performance Ranking")
    ax.set_xlim(0, max(df["avg_marks"]) + 12)

    for _, row in df.iterrows():
        ax.text(row["avg_marks"] + 0.4, row["department_name"], f'{row["avg_marks"]:.1f}', color=SUBTEXT, va="center")

    return finish_figure(fig)
