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