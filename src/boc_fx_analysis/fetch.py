import requests
import pandas as pd
from pathlib import Path


def parse_observations(data, series):
    """
    Parses the observations from the Bank of Canada Valet API response.
    """
    rows = []

    for obs in data["observations"]:
        row = {"date": obs["d"]}
        for code in series:
            if code in obs:
                row[code] = float(obs[code]["v"])
        rows.append(row)

    df = pd.DataFrame(rows)
    df["date"] = pd.to_datetime(df["date"])
    df = df.set_index("date").sort_index()
    return df.dropna()


def fetch_fx(series, start_date, cached_path=None):
    """
    Fetches foreign exchange (FX) data for a given series and start date.

    Parameters:
    - series: The FX series to fetch (e.g., 'EURUSD', 'GBPUSD').
    - start_date: The start date for the data in 'YYYY-MM-DD' format.
    - cached_path: Optional path to cache the fetched data.

    Returns:
    - A DataFrame containing the FX data.
    """

    if cached_path and Path(cached_path).exists():
        # Load from cache if available
        df = pd.read_csv(cached_path, parse_dates=["date"], index_col="date")
        return df

    url = f"https://www.bankofcanada.ca/valet/observations/{','.join(series)}/json"
    response = requests.get(url, params={"start_date": start_date}, timeout=30)
    response.raise_for_status()
    df = parse_observations(response.json(), series)

    if cached_path:
        Path(cached_path).parent.mkdir(parents=True, exist_ok=True)
        # Save to cache for future use
        df.to_csv(cached_path)
    return df
