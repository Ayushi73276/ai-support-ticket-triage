import pandas as pd


def add_technical_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """Adds SMA-20, SMA-50, Bollinger Bands, and 14-day RSI to price dataframe."""
    data = df.copy()
    close = data["Close"]

    # Moving Averages & Bollinger Bands
    data["SMA_20"] = close.rolling(window=20).mean()
    data["SMA_50"] = close.rolling(window=50).mean()
    rolling_std = close.rolling(window=20).std()
    data["Upper_Band"] = data["SMA_20"] + (2 * rolling_std)
    data["Lower_Band"] = data["SMA_20"] - (2 * rolling_std)

    # 14-Day RSI Calculation
    delta = close.diff()
    gain = delta.clip(lower=0).rolling(window=14).mean()
    loss = (-delta.clip(upper=0)).rolling(window=14).mean()
    rs = gain / loss.replace(0, 1e-9)
    data["RSI_14"] = 100 - (100 / (1 + rs))

    return data
