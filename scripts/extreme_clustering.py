from pathlib import Path

import matplotlib.pyplot as plt

from boc_fx_analysis.extremes import flag_extremes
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
    """Monthly extreme counts to show volatility clustering."""
    root = Path(__file__).resolve().parent.parent
    prices = fetch_fx(SERIES, "2021-01-01", str(root / "data" / "raw" / "fx.csv"))
    rets = log_returns(prices)
    mask = flag_extremes(rets, window=90, sigma=2.0)
    monthly = mask.resample("ME").sum()

    fig, ax = plt.subplots(figsize=FIGSIZE)
    for code in SERIES:
        cur = CODE_TO_CUR[code]
        ax.plot(monthly.index, monthly[code], label=f"{cur}/CAD",
                color=COLORS[cur])
    apply_style(ax, "Date", "Extremes per month", "Volatility Clustering (w90, 2σ)")

    (root / "figures").mkdir(parents=True, exist_ok=True)
    fig.savefig(root / "figures" / "extreme_clustering.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
