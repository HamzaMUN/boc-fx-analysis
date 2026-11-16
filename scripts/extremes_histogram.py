from pathlib import Path

import matplotlib.pyplot as plt

from boc_fx_analysis.extremes import flag_extremes
from boc_fx_analysis.fetch import fetch_fx
from boc_fx_analysis.returns import log_returns
from boc_fx_analysis.style import COLORS


SERIES = ["FXUSDCAD", "FXEURCAD", "FXGBPCAD", "FXJPYCAD"]
CODE_TO_CUR = {
    "FXUSDCAD": "USD",
    "FXEURCAD": "EUR",
    "FXGBPCAD": "GBP",
    "FXJPYCAD": "JPY",
}


def main():
    """Plot 2x2 return histograms with 2-sigma extremes."""
    root = Path(__file__).resolve().parent.parent
    prices = fetch_fx(SERIES, "2021-01-01", str(root / "data" / "raw" / "fx.csv"))
    rets = log_returns(prices)
    mask = flag_extremes(rets, window=90, sigma=2.0)

    fig, axes = plt.subplots(2, 2, figsize=(12, 8), sharex=False)
    for ax, code in zip(axes.flat, SERIES):
        cur = CODE_TO_CUR[code]
        vals = rets[code]
        ext = vals[mask[code]]
        ax.hist(vals, bins=50, color=COLORS[cur], alpha=0.6)
        ax.hist(ext, bins=15, color="red", alpha=0.8)
        ax.set_title(f"{cur}/CAD tails (2σ, w90)")
        ax.set_xlabel("Daily log return")
        ax.set_ylabel("Count")
    fig.tight_layout()

    (root / "figures").mkdir(parents=True, exist_ok=True)
    fig.savefig(root / "figures" / "extremes_histogram.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
