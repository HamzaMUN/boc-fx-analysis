from pathlib import Path

import matplotlib.pyplot as plt

from boc_fx_analysis.fetch import fetch_fx
from boc_fx_analysis.returns import log_returns
from boc_fx_analysis.style import COLORS, FIGSIZE, apply_style


SERIES = ["FXUSDCAD", "FXEURCAD", "FXGBPCAD", "FXJPYCAD"]
CODE_TO_CUR = {
    "FXUSDCAD": "USD",
    "FXEURCAD": "EUR",
    "FXGBPCAD": "GBP",
    "FXJPYCAD": "JPY",
}


def main():
    """Fetch FX data and plot daily log returns."""
    root = Path(__file__).resolve().parent.parent
    prices = fetch_fx(SERIES, "2021-01-01", str(root / "data" / "raw" / "fx.csv"))
    rets = log_returns(prices)

    fig, ax = plt.subplots(figsize=FIGSIZE)
    for code in SERIES:
        cur = CODE_TO_CUR[code]
        ax.plot(rets.index, rets[code], label=f"{cur}/CAD",
                color=COLORS[cur], linewidth=0.8)
    apply_style(ax, "Date", "Daily log return", "Daily Log Returns vs CAD")

    (root / "figures").mkdir(parents=True, exist_ok=True)
    fig.savefig(root / "figures" / "log_returns.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
