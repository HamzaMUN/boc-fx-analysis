# boc-fx-analysis

Quantitative time-series analysis of Bank of Canada foreign exchange rates. This project analyzes daily log returns, rolling volatility, and statistical sensitivities to extreme tail shocks across G4 currencies (USD, EUR, GBP, JPY).

## Prerequisites

This project utilizes `uv` for dependency management and virtual environment isolation. 
* Install `uv`: `curl -LsSf https://astral.sh/uv/install.sh | sh`

## Setup Instructions

1. Clone the repository and navigate into the directory:
   ```bash
   git clone git@github.com:HamzaMUN/boc-fx-analysis.git
   cd boc-fx-analysis
   ```
2. Sync the dependencies and generate the isolated virtual environment:
   ```bash
   uv sync
   ```
3. Activate the virtual environment:
   ```bash
   source .venv/bin/activate
   ```

## Reproducing Figures

Data auto-fetches from the Bank of Canada Valet API on first run and caches to `data/raw/fx.csv`. No manual download needed.

Build all 8 figures:
```bash
uv sync
uv run python scripts/run_all.py
```

Or individually:
```bash
uv run python scripts/g4_trajectories.py
uv run python scripts/log_returns.py
uv run python scripts/rolling_volatility.py
uv run python scripts/value_at_risk.py
uv run python scripts/extremes_histogram.py
uv run python scripts/sensitivity_heatmap.py
uv run python scripts/extreme_clustering.py
uv run python scripts/trend_regression.py
```

Outputs go to `figures/*.png` in report order.