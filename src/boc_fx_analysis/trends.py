import pandas as pd
import numpy as np
from scipy import stats


def rolling_mean(prices: pd.Series, window: int) -> pd.Series:
    """
    Calculate the rolling mean of a time series.

    Parameters:
    prices (pd.Series): A pandas Series containing the time series data.
    window (int): The size of the moving window.

    Returns:
    pd.Series: A pandas Series containing the rolling mean.
    """
    return prices.rolling(window=window).mean()


def linear_trend(series: pd.Series) -> pd.Series:
    """
    Calculate the linear trend of a time series using linear regression.

    Parameters:
    series (pd.Series): A pandas Series containing the time series data.

    Returns:
    pd.Series: A pandas Series containing the linear trend values.
    """
    x = np.arange(len(series))
    slope, intercept, _, _, _ = stats.linregress(x, series)
    trend = slope * x + intercept
    return pd.Series(trend, index=series.index)
