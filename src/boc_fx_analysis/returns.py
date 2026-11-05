import numpy as np
import pandas as pd


def log_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate log returns from price data.

    Parameters
    ----------
    prices : pd.DataFrame
        DataFrame containing price data with datetime index.

    Returns
    -------
    pd.DataFrame
        DataFrame containing log returns.
    """
    return np.log(prices / prices.shift(1)).dropna()


def rolling_volatility(
    returns: pd.DataFrame, window: int, trading_days: int = 252
) -> pd.DataFrame:
    """
    Calculate rolling volatility from returns data.

    Parameters
    ----------
    returns : pd.DataFrame
        DataFrame containing returns data with datetime index.
    window : int
        The size of the rolling window (in days).
    trading_days : int, optional
        Number of trading days in a year (default is 252).

    Returns
    -------
    pd.DataFrame
        DataFrame containing rolling volatility.
    """
    return returns.rolling(window=window).std() * np.sqrt(trading_days)


def historical_var(returns: pd.DataFrame, alpha: float = 0.05) -> pd.Series:
    """
    Calculate historical value-at-risk from returns data.

    Parameters
    ----------
    returns : pd.DataFrame
        DataFrame containing returns data with datetime index.
    alpha : float, optional
        Significance level for the value-at-risk calculation (default is 0.05).

    Returns
    -------
    pd.Series
        Series containing historical value-at-risk.
    """
    return returns.quantile(alpha)
