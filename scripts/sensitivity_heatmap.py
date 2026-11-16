from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from boc_fx_analysis.extremes import count_extremes, flag_extremes
from boc_fx_analysis.fetch import fetch_fx
from boc_fx_analysis.returns import log_returns


SERIES = ["FXUSDCAD", "FXEURCAD", "FXGBPCAD", "FXJPYCAD"]
CURS = ["USD", "EUR", "GBP", "JPY"]
WINDOWS = [30, 90, 252]
SIGMAS = [2.0, 3.0]


def main():
    """Heatmap of extreme counts over windows x sigmas."""
    root = Path(__file__).resolve().parent.parent
    prices = fetch_fx(SERIES, "2021-01-01", str(root / "data" / "raw" / "fx.csv"))
    rets = log_returns(prices)

    cols = [f"w{w}/{s}σ" for w in WINDOWS for s in SIGMAS]
    grid = np.zeros((len(SERIES), len(cols)))
    for j, w in enumerate(WINDOWS):
        for k, s in enumerate(SIGMAS):
            mask = flag_extremes(rets, window=w, sigma=s)
            counts = count_extremes(mask)
            grid[:, j * len(SIGMAS) + k] = [counts[c] for c in SERIES]

    fig, ax = plt.subplots(figsize=(10, 6))
    im = ax.imshow(grid, aspect="auto")
    ax.set_xticks(range(len(cols)))
    ax.set_xticklabels(cols, rotation=45, ha="right")
    ax.set_yticks(range(len(CURS)))
    ax.set_yticklabels(CURS)
    ax.set_title("Extreme Counts: Window × Sigma Sensitivity")
    fig.colorbar(im, ax=ax, label="Count")
    fig.tight_layout()

    (root / "figures").mkdir(parents=True, exist_ok=True)
    fig.savefig(root / "figures" / "sensitivity_heatmap.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
