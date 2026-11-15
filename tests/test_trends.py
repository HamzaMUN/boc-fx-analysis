import numpy as np
import pandas as pd
import pytest

from boc_fx_analysis.trends import (
    rolling_mean,
    linear_trend
)


@pytest.mark.parametrize("window", [1, 2, 3, 4])
def test_rolling_mean_known_values(window):
    """Test rolling_mean with a known input and expected output."""
    prices = pd.Series([1, 2, 3, 4, 5])
    expected = prices.rolling(window=window).mean()
    result = rolling_mean(prices, window)
    pd.testing.assert_series_equal(result, expected)


def test_linear_trend_recovers_slope():
    """Test that linear_trend recovers the slope of a known linear series."""
    slope = 2.0
    intercept = 5.0
    x = np.arange(10)
    series = pd.Series(slope * x + intercept)

    trend = linear_trend(series)

    # The trend should be close to the original series
    pd.testing.assert_series_equal(trend, series, check_exact=False, rtol=1e-5)
