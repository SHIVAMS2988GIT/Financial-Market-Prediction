# Stock Market Analysis & Forecasting App

An interactive time-series analysis and forecasting web application built with **Streamlit**, **Prophet**, **yfinance**, and **Plotly**. Users can fetch historical stock data, visualize closing price trends, and generate multi-year price forecasts with uncertainty intervals.

## Features
- **Live Historical Data:** Fetches historical stock prices directly from Yahoo Finance (`yfinance`) for multiple tickers (`AAPL`, `GOOG`, `MSFT`, `AMZN`, `TSLA`) with custom date ranges.
- **Interactive Visualizations:** Plots historical closing prices with interactive range sliders using Plotly.
- **Time-Series Forecasting:** Uses Meta's **Prophet** library to forecast stock trends for 1 to 4 years, outputting predicted values (`yhat`) along with upper and lower confidence bounds (`yhat_upper`, `yhat_lower`).
- **Cached Data Loading:** Uses `@st.cache_data` in Streamlit to avoid redundant API calls and keep the UI responsive.

## Tech Stack
- **Language:** Python
- **Web Framework:** Streamlit
- **Data & Forecasting:** Pandas, `yfinance`, Prophet
- **Visualization:** Plotly

## How to Run Locally

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
