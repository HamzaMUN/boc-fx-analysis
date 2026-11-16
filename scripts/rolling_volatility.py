from pathlib import Path

import matplotlib.pyplot as plt

from boc_fx_analysis.fetch import fetch_fx
from boc_fx_analysis.returns import log_returns, rolling_volatility
from boc_fx_analysis.style import FIGSIZE, apply_style


SERIES = ["FXUSDCAD", "FXEURCAD", "FXGBPCAD", "FXJPYCAD"]
WINDOWS = [30, 90, 252]


def main():
    """Fetch FX data and plot USD rolling volatility."""
    root = Path(__file__).resolve().parent.parent
    prices = fetch_fx(SERIES, "2021-01-01", str(root / "data" / "raw" / "fx.csv"))
    rets = log_returns(prices)
    vols = {w: rolling_volatility(rets, w) for w in WINDOWS}

    fig, ax = plt.subplots(figsize=FIGSIZE)
    for w in WINDOWS:
        ax.plot(vols[w].index, vols[w]["FXUSDCAD"], label=f"{w}d window")
    apply_style(ax, "Date", "Annualized volatility", "USD/CAD Rolling Volatility")

    (root / "figures").mkdir(parents=True, exist_ok=True)
    fig.savefig(root / "figures" / "rolling_volatility.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
