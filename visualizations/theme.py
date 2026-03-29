import matplotlib.pyplot as plt


BACKGROUND = "#09090b"
PANEL = "#101014"
TEXT = "#f6f1e8"
SUBTEXT = "#c1b9aa"
GRID = "#3a3223"
ACCENT = "#d4af37"
ACCENT_SOFT = "#f0cf7f"
SUCCESS = "#77d6aa"
WARNING = "#ffbb63"
DANGER = "#ff7d7d"
MUTED = "#7a7268"


def apply_dark_theme(ax, title):
    fig = ax.figure
    fig.patch.set_facecolor(BACKGROUND)
    ax.set_facecolor(PANEL)
    ax.set_title(title, color=TEXT, fontsize=15, pad=14, weight="bold")
    ax.tick_params(colors=SUBTEXT, labelsize=10)
    ax.xaxis.label.set_color(SUBTEXT)
    ax.yaxis.label.set_color(SUBTEXT)
    for spine in ax.spines.values():
        spine.set_color("#2d271b")
    ax.grid(True, color=GRID, linestyle="--", linewidth=0.8, alpha=0.35)


def finish_figure(fig):
    fig.tight_layout()
    return fig
