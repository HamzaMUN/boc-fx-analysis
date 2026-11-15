from pathlib import Path

import matplotlib.pyplot as plt

from boc_fx_analysis.fetch import fetch_fx
from boc_fx_analysis.style import COLORS, FIGSIZE, apply_style


SERIES = ["FXUSDCAD", "FXEURCAD", "FXGBPCAD", "FXJPYCAD"]
CODE_TO_CUR = {
    "FXUSDCAD": "USD",
    "FXEURCAD": "EUR",
    "FXGBPCAD": "GBP",
    "FXJPYCAD": "JPY",
}


def main():
    """Fetch FX data and plot G4 trajectories vs CAD."""
    root = Path(__file__).resolve().parent.parent
    df = fetch_fx(SERIES, "2021-01-01", str(root / "data" / "raw" / "fx.csv"))

    fig, ax = plt.subplots(figsize=FIGSIZE)
    for code in SERIES:
        cur = CODE_TO_CUR[code]
        values = df[code] * 100 if cur == "JPY" else df[code]
        suffix = " (x100)" if cur == "JPY" else ""
        ax.plot(df.index, values, label=f"{cur}/CAD{suffix}",
                color=COLORS[cur])
    apply_style(ax, "Date", "Exchange Rate in CAD", "G4 vs CAD (2021-)")

    (root / "figures").mkdir(parents=True, exist_ok=True)
    fig.savefig(root / "figures" / "g4_trajectories.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
