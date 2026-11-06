import pandas as pd


def flag_extremes(
    returns: pd.DataFrame, window: int, sigma: float = 2.0
) -> pd.DataFrame:
    """
    Flag extreme returns based on a rolling window and standard deviation threshold.

    Parameters:
    returns (pd.DataFrame): A pandas DataFrame of returns.
    window (int): The size of the rolling window for mean and std calculation.
    sigma (float): The number of std for the extreme threshold. Default is 2.0.

    Returns:
    pd.DataFrame: Boolean flags. First window-1 rows are False (warmup).
    """
    rolling_mean = returns.rolling(window=window).mean()
    rolling_std = returns.rolling(window=window).std()

    upper_threshold = rolling_mean + sigma * rolling_std
    lower_threshold = rolling_mean - sigma * rolling_std

    extremes_flag = (returns > upper_threshold) | (returns < lower_threshold)

    return extremes_flag


def count_extremes(mask: pd.DataFrame) -> pd.Series:
    """
    Count the number of extreme returns flagged in the boolean DataFrame.

    Parameters:
    mask (pd.DataFrame): A boolean DataFrame where True indicates an extreme return.

    Returns:
    pd.Series: Per-column counts of extreme returns.
    """
    return mask.sum()
