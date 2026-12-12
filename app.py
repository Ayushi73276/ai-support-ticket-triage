import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from data.market_simulator import ASSET_PROFILES, generate_asset_history
from src.indicators import add_technical_indicators
from src.risk_metrics import compute_risk_summary

st.set_page_config(page_title="Quantitative Stock & Risk Analyzer", page_icon="📈", layout="wide")

st.title("📈 Quantitative Stock & Portfolio Risk Intelligence Engine")
st.write("Modular **FinTech & Quantitative Analytics** platform computing **Sharpe Ratio, Maximum Drawdown, 95% Value-at-Risk (VaR), Bollinger Bands, and RSI-14**.")

# Sidebar Controls
st.sidebar.header("📊 Market & Risk Settings")
data_source = st.sidebar.radio("Data Source:", ["Simulated Market Asset", "Upload Custom Price CSV"])

if data_source == "Simulated Market Asset":
    selected_asset = st.sidebar.selectbox("Select Asset:", list(ASSET_PROFILES.keys()))
    lookback_days = st.sidebar.slider("Trading Days History:", min_value=120, max_value=730, value=365, step=30)
    raw_df = generate_asset_history(selected_asset, days=lookback_days)
else:
    selected_asset = "Custom Uploaded Asset"
    uploaded_csv = st.sidebar.file_uploader("Upload CSV (needs 'Date' & 'Close' columns)", type=["csv"])
    if uploaded_csv is not None:
        raw_df = pd.read_csv(uploaded_csv)
        raw_df["Date"] = pd.to_datetime(raw_df["Date"])
    else:
        st.info("👈 Upload a CSV file with `Date` and `Close` columns, or switch to **Simulated Market Asset**.")
        st.stop()

df = add_technical_indicators(raw_df)
risk = compute_risk_summary(df)

# Top KPI Cards
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Latest Price", f"₹ {risk['latest_price']:,.2f}", f"{risk['total_return_pct']}%")
k2.metric("Sharpe Ratio", f"{risk['sharpe_ratio']}", "Risk-Adjusted")
k3.metric("Annual Volatility", f"{risk['ann_volatility_pct']}%")
k4.metric("Max Drawdown", f"{risk['max_drawdown_pct']}%")
k5.metric("95% Daily VaR", f"{risk['var_95_pct']}%", "Tail Risk")

st.divider()

# Price + Bollinger Bands + Moving Averages Chart
col_main, col_side = st.columns([1.6, 1])

with col_main:
    st.subheader(f"Price Trend, Moving Averages & Bollinger Bands — {selected_asset}")
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.plot(df["Date"], df["Close"], label="Close Price", color="#38bdf8", linewidth=1.8)
    ax.plot(df["Date"], df["SMA_20"], label="SMA 20", color="#f59e0b", linestyle="--", linewidth=1.2)
    ax.plot(df["Date"], df["SMA_50"], label="SMA 50", color="#a855f7", linestyle="--", linewidth=1.2)
    ax.fill_between(df["Date"], df["Lower_Band"], df["Upper_Band"], color="#38bdf8", alpha=0.1, label="Bollinger Band")
    ax.set_ylabel("Price (₹)")
    ax.legend(loc="upper left", fontsize=8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    st.pyplot(fig)

with col_side:
    st.subheader("RSI-14 Momentum & Drawdown")
    latest_rsi = round(float(df["RSI_14"].dropna().iloc[-1]), 1)
    if latest_rsi >= 70:
        rsi_signal = "🔴 Overbought Zone (>70)"
    elif latest_rsi <= 30:
        rsi_signal = "🟢 Oversold Zone (<30)"
    else:
        rsi_signal = "🟡 Neutral Momentum (30–70)"

    st.metric("Current RSI (14-Day)", f"{latest_rsi}", rsi_signal)

    fig2, ax2 = plt.subplots(figsize=(5, 2.8))
    ax2.fill_between(df["Date"], risk["drawdown_series"], 0, color="#ef4444", alpha=0.45)
    ax2.set_title("Historical Drawdown (%)", fontsize=10)
    ax2.set_ylabel("Drawdown %")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    st.pyplot(fig2)
    