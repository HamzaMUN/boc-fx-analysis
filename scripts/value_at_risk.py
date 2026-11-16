from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from boc_fx_analysis.fetch import fetch_fx
from boc_fx_analysis.returns import historical_var, log_returns
from boc_fx_analysis.style import FIGSIZE, apply_style


SERIES = ["FXUSDCAD", "FXEURCAD", "FXGBPCAD", "FXJPYCAD"]
CURS = ["USD", "EUR", "GBP", "JPY"]
ALPHAS = [0.05, 0.01]


def main():
    """Fetch FX data and plot historical VaR per currency."""
    root = Path(__file__).resolve().parent.parent
    prices = fetch_fx(SERIES, "2021-01-01", str(root / "data" / "raw" / "fx.csv"))
    rets = log_returns(prices)
    var = {a: historical_var(rets, a) for a in ALPHAS}

    x = np.arange(len(SERIES))
    width = 0.35
    fig, ax = plt.subplots(figsize=FIGSIZE)
    ax.bar(x - width / 2, [var[0.05][s] for s in SERIES], width, label="5% VaR")
    ax.bar(x + width / 2, [var[0.01][s] for s in SERIES], width, label="1% VaR")
    ax.set_xticks(x)
    ax.set_xticklabels(CURS)
    apply_style(ax, "Currency", "Daily log return", "Historical VaR vs CAD")

    (root / "figures").mkdir(parents=True, exist_ok=True)
    fig.savefig(root / "figures" / "value_at_risk.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
