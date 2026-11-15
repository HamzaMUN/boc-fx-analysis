import pandas as pd
import pytest

from boc_fx_analysis.extremes import (
    flag_extremes,
    count_extremes
)


def _shock_returns():
    """Generate a DataFrame of returns with a known extreme value."""
    data = {
        "USD": [0.01, 0.02, -0.01, 0.03, 0.02, 0.5],
        "EUR": [0.01, 0.02, -0.01, 0.03, 0.02, -0.4],
    }
    return pd.DataFrame(data)


@pytest.mark.parametrize("sigma", [1.0, 2.0])
def test_flag_shape_dtype_warmup(sigma):
    """Test that the output shape and dtype are correct, and warmup rows are False."""
    returns = _shock_returns()
    window = 3
    extremes_flag = flag_extremes(returns, window=window, sigma=sigma)

    # Check shape
    assert extremes_flag.shape == returns.shape, "Output shape mismatch."

    # Check dtype
    assert (extremes_flag.dtypes == bool).all()

    # Check warmup rows
    warmup_total = extremes_flag.iloc[:window - 1].sum().sum()
    assert warmup_total == 0, "Warmup rows should be False."


def test_sigma_monotonicity():
    """Test that increasing sigma results in fewer flagged extremes."""
    returns = _shock_returns()
    window = 3

    extremes_flag_sigma1 = flag_extremes(returns, window=window, sigma=1.0)
    extremes_flag_sigma2 = flag_extremes(returns, window=window, sigma=2.0)

    count_sigma1 = count_extremes(extremes_flag_sigma1).sum()
    count_sigma2 = count_extremes(extremes_flag_sigma2).sum()

    assert count_sigma1 >= count_sigma2, (
        "Increasing sigma should result in fewer flagged extremes."
    )


def test_count_matches_sum():
    """Test that count_extremes matches the sum of True values in the mask."""
    returns = _shock_returns()
    window = 3
    extremes_flag = flag_extremes(returns, window=window, sigma=2.0)

    count = count_extremes(extremes_flag)
    expected_count = extremes_flag.sum()

    pd.testing.assert_series_equal(count, expected_count, check_names=False)
