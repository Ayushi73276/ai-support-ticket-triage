import numpy as np
import pandas as pd

ASSET_PROFILES = {
    "TECH-ALPHA (High Growth Tech)": {"start": 1850.0, "drift": 0.18, "vol": 0.28, "seed": 101},
    "FIN-CORE (Banking & FinTech)": {"start": 1240.0, "drift": 0.12, "vol": 0.19, "seed": 202},
    "GREEN-ENERGY (Renewable Index)": {"start": 640.0, "drift": 0.22, "vol": 0.35, "seed": 303},
    "PHARMA-NOVA (Defensive Healthcare)": {"start": 2150.0, "drift": 0.10, "vol": 0.14, "seed": 404},
}


def generate_asset_history(asset_name: str, days: int = 365) -> pd.DataFrame:
    """Simulates realistic daily stock prices using Geometric Brownian Motion."""
    profile = ASSET_PROFILES.get(asset_name, ASSET_PROFILES["TECH-ALPHA (High Growth Tech)"])
    np.random.seed(profile["seed"])

    dates = pd.bdate_range(end=pd.Timestamp.today().normalize(), periods=days)
    n = len(dates)

    dt = 1 / 252
    daily_returns = np.random.normal(
        loc=(profile["drift"] - 0.5 * profile["vol"] ** 2) * dt,
        scale=profile["vol"] * np.sqrt(dt),
        size=n
    )

    price_series = profile["start"] * np.exp(np.cumsum(daily_returns))
    volumes = np.random.randint(150000, 1200000, size=n)

    return pd.DataFrame({
        "Date": dates,
        "Close": np.round(price_series, 2),
        "Volume": volumes
    })
