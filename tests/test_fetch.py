import pandas as pd

from boc_fx_analysis.fetch import (
    parse_observations,
    fetch_fx
)


def test_parse_observations_builds_frame():
    """Test that parse_observations correctly builds a DataFrame from sample data."""
    sample_data = {
        "observations": [
            {"d": "2024-01-01", "EURUSD": {"v": "1.10"}, "GBPUSD": {"v": "1.30"}},
            {"d": "2024-01-02", "EURUSD": {"v": "1.11"}, "GBPUSD": {"v": "1.31"}},
            {"d": "2024-01-03", "EURUSD": {"v": "1.12"}, "GBPUSD": {"v": "1.32"}},
        ]
    }
    series = ["EURUSD", "GBPUSD"]
    df = parse_observations(sample_data, series)

    expected_index = pd.to_datetime(
        ["2024-01-01", "2024-01-02", "2024-01-03"]
    ).rename("date")

    expected_data = {
        "EURUSD": [1.10, 1.11, 1.12],
        "GBPUSD": [1.30, 1.31, 1.32]
    }
    expected_df = pd.DataFrame(expected_data, index=expected_index)

    pd.testing.assert_frame_equal(df, expected_df)


def test_fetch_uses_cache(tmp_path):
    """Test that fetch_fx uses the cache when available."""
    series = ["EURUSD"]
    start_date = "2024-01-01"
    cached_file = tmp_path / "cached_data.csv"

    # Create a dummy cached file
    dummy_data = pd.DataFrame({
        "date": pd.to_datetime(["2024-01-01", "2024-01-02"]),
        "EURUSD": [1.10, 1.11]
    }).set_index("date")
    dummy_data.to_csv(cached_file)

    # Fetch data using the cache
    df = fetch_fx(series, start_date, cached_path=str(cached_file))

    # The returned DataFrame should match the dummy data
    pd.testing.assert_frame_equal(df, dummy_data)
