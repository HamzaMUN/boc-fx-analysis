import matplotlib.pyplot as plt

FIGSIZE = (12, 8)
COLORS = {
    "USD": "#1f77b4",
    "EUR": "#ff7f0e",
    "GBP": "#2ca02c",
    "JPY": "#d62728",
}
LABEL_FONT_SIZE = 14
TITLE_FONT_SIZE = 16


def apply_style(ax, xlabel, ylabel, title):
    """Apply consistent styling to a matplotlib Axes object."""
    ax.set_xlabel(xlabel, fontsize=LABEL_FONT_SIZE)
    ax.set_ylabel(ylabel, fontsize=LABEL_FONT_SIZE)
    ax.set_title(title, fontsize=TITLE_FONT_SIZE)
    ax.grid(True, linestyle='--', alpha=0.7)
    ax.legend(loc="best", fontsize=LABEL_FONT_SIZE)
    plt.tight_layout()
