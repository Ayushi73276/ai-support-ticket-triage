import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from data.market_simulator import generate_asset_history
from src.indicators import add_technical_indicators
from src.risk_metrics import compute_risk_summary


def test_quant_pipeline():
    df = generate_asset_history("TECH-ALPHA (High Growth Tech)", days=200)
    enriched = add_technical_indicators(df)
    summary = compute_risk_summary(enriched)

    assert "RSI_14" in enriched.columns
    assert "SMA_20" in enriched.columns
    assert summary["max_drawdown_pct"] <= 0
    assert summary["ann_volatility_pct"] > 0
    