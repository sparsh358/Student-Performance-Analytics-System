import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from backend.data_access import get_subject_difficulty
from visualizations.theme import ACCENT, SUBTEXT, apply_dark_theme, finish_figure


def plot_subject_difficulty_filtered(mode="all", limit=None):
    df = get_subject_difficulty()

    # Sorting only affects order, NOT color meaning
    if mode == "hard":
        df = df.sort_values("avg_marks", ascending=True)
        title = "Hardest Subjects (Dark = Harder)"
    elif mode == "easy":
        df = df.sort_values("avg_marks", ascending=False)
        title = "Easiest Subjects (Light = Easier)"
    else:
        df = df.sort_values("avg_marks", ascending=True)
        title = "Subject Difficulty Overview (Dark = Harder)"

    if limit:
        df = df.head(limit)

    # 🔥 CONSISTENT DIFFICULTY-BASED COLOR LOGIC
    normalized_marks = df["avg_marks"] / df["avg_marks"].max()
    difficulty_score = 1 - normalized_marks  # key idea

    # High contrast
    norm = mcolors.PowerNorm(gamma=0.5)

    # Green palette
    colors = plt.cm.cividis(norm(difficulty_score))

    fig, ax = plt.subplots(figsize=(10, max(6, 0.48 * len(df))))

    bars = ax.barh(
        df["subject_name"],
        df["avg_marks"],
        color=colors
    )

    ax.set_xlabel("Average Marks")
    ax.set_ylabel("Subject")
    ax.invert_yaxis()
    apply_dark_theme(ax, title)

    # Value labels
    for bar in bars:
        ax.text(
            bar.get_width() + 0.4,
            bar.get_y() + bar.get_height() / 2,
            f"{bar.get_width():.1f}",
            va="center",
            fontsize=8,
            color=SUBTEXT
        )

    return finish_figure(fig)
