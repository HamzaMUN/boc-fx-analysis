from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from boc_fx_analysis.fetch import fetch_fx
from boc_fx_analysis.style import COLORS, FIGSIZE, apply_style
from boc_fx_analysis.trends import rolling_mean


SERIES = ["FXUSDCAD", "FXEURCAD", "FXGBPCAD", "FXJPYCAD"]


def main():
    """USD price with 90d mean and OLS trend."""
    root = Path(__file__).resolve().parent.parent
    prices = fetch_fx(SERIES, "2021-01-01", str(root / "data" / "raw" / "fx.csv"))
    usd = prices["FXUSDCAD"]
    avg90 = rolling_mean(usd, 90)
    x = np.arange(len(usd))
    slope, intercept = np.polyfit(x, usd.to_numpy(), 1)

    fig, ax = plt.subplots(figsize=FIGSIZE)
    ax.plot(usd.index, usd, color=COLORS["USD"], alpha=0.5, label="USD/CAD")
    ax.plot(avg90.index, avg90, color="black", label="90d mean")
    ax.plot(usd.index, slope * x + intercept, color="red",
            linestyle="--", label=f"OLS slope={slope:.2e}")
    apply_style(ax, "Date", "CAD per USD", "USD/CAD Trend + 90d Mean")

    (root / "figures").mkdir(parents=True, exist_ok=True)
    fig.savefig(root / "figures" / "trend_regression.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
