import numpy as np
import pandas as pd


def compute_risk_summary(df: pd.DataFrame, risk_free_rate: float = 0.06) -> dict:
    """Calculates key institutional quantitative risk and return metrics."""
    close = df["Close"]
    daily_ret = close.pct_change().dropna()

    total_return_pct = ((close.iloc[-1] / close.iloc[0]) - 1) * 100
    ann_volatility_pct = daily_ret.std() * np.sqrt(252) * 100
    ann_return = daily_ret.mean() * 252
    sharpe_ratio = (ann_return - risk_free_rate) / (daily_ret.std() * np.sqrt(252) + 1e-9)

    # Maximum Drawdown
    cumulative_max = close.cummax()
    drawdown = (close - cumulative_max) / cumulative_max
    max_drawdown_pct = drawdown.min() * 100

    # 95% Historical Daily Value-at-Risk (VaR)
    var_95_pct = np.percentile(daily_ret, 5) * 100

    return {
        "latest_price": round(float(close.iloc[-1]), 2),
        "total_return_pct": round(float(total_return_pct), 2),
        "ann_volatility_pct": round(float(ann_volatility_pct), 2),
        "sharpe_ratio": round(float(sharpe_ratio), 2),
        "max_drawdown_pct": round(float(max_drawdown_pct), 2),
        "var_95_pct": round(float(var_95_pct), 2),
        "drawdown_series": drawdown * 100
    }
