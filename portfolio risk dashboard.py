import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
from streamlit_autorefresh import st_autorefresh

# Configure page title and main headers
st.title("Portfolio Performance Dashboard")
st.header("This is a simple program to compare performance and risk of stock values")

# Toggle periodic page refreshes when enabled
auto_refresh = st.checkbox("Enable Auto Refresh (every 5 seconds)")
if auto_refresh:
    st_autorefresh(interval=5000, limit=None, key="stockrefresh")

# Define the stock tickers to compare and display them
tickers = ["AAPL", "NVDA", "MSFT"]
st.markdown("_List of Stocks Currently Available_")
st.write(tickers)
st.divider()

# Set the date window for historical market data from 2021 to 2026
start_date = "2021-01-01"
end_date = "2026-01-01"

# Download historical data for all tickers at once
all_data = yf.download(tickers, start=start_date, end=end_date)

# Display individual preview tables and closing price charts for each ticker
for ticker in tickers:
    ticker_df = all_data.xs(ticker, level=1, axis=1) if isinstance(all_data.columns, pd.MultiIndex) else all_data
    st.markdown(f"_{ticker} Historical Price Data_")
    st.write(ticker_df.head())
    st.markdown(f"Historical data chart for {ticker}:")
    st.line_chart(ticker_df["Close"])
    st.divider()

# Display a combined closing price chart across all tickers
st.markdown("_Combined Historical Closing Prices_")
st.write(all_data["Close"].head())
st.line_chart(all_data["Close"])
st.divider()

# Calculate and display daily returns, average return, volatility, and Sharpe ratio per stock
st.markdown("_Daily Return and Risk Metrics_")
for ticker in tickers:
    close_prices = all_data["Close"][ticker]
    daily_returns = close_prices.pct_change()

    st.write(f"{ticker} Daily Returns:")
    st.write(daily_returns)

    avg_return = daily_returns.mean()
    st.write(f"{ticker} Daily Average Returns:")
    st.write(avg_return)

    std_dev = daily_returns.std()
    st.write(f"{ticker} Standard Deviation:")
    st.write(std_dev)

    # Compute return-to-volatility ratio (assuming a zero risk-free rate)
    sharpe_ratio = avg_return / std_dev if std_dev != 0 else np.nan
    st.write(f"{ticker} Sharpe Ratio:", sharpe_ratio)
    st.divider()
