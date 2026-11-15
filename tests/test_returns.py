import numpy as np
import pandas as pd
import pytest

from boc_fx_analysis.returns import (
    log_returns,
    rolling_volatility,
    historical_var
)


def test_log_returns_known_values():
    """Log returns match ln(P_t / P_{t-1})."""
    prices = pd.DataFrame({"USD": [100.0, 105.0, 110.0]})
    result = log_returns(prices)
    expected = np.log(np.array([105.0 / 100.0, 110.0 / 105.0]))
    assert np.allclose(result["USD"].to_numpy(), expected)


@pytest.mark.parametrize("window", [2, 3])
def test_rolling_volatility_window_and_annualization(window):
    """Rolling vol equals pandas std(ddof=1) * sqrt(252)."""
    rets = pd.DataFrame({"USD": [0.01, 0.02, -0.01, 0.03, 0.02]})
    result = rolling_volatility(rets, window, 252)
    expected = rets["USD"].rolling(window).std() * np.sqrt(252)
    assert np.allclose(
        result["USD"].dropna().to_numpy(),
        expected.dropna().to_numpy(),
    )


def test_historical_var_quantile():
    """VaR equals 5% quantile."""
    rets = pd.DataFrame({"USD": [0.01, 0.02, -0.01, 0.03, 0.02]})
    result = historical_var(rets, 0.05)
    assert np.isclose(result["USD"], rets["USD"].quantile(0.05))
