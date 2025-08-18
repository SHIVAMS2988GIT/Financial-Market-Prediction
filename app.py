import streamlit as st
import pandas as pd
import yfinance as yf
from prophet import Prophet
from prophet.plot import plot_plotly
from plotly import graph_objs as go
from datetime import date

# ---------------------------
# Phase 1: Title & Inputs
# ---------------------------
st.set_page_config(page_title="📈 Stock Market Analysis", layout="wide")
st.title("📊 Stock Market Analysis & Forecasting App")

# Sidebar for user inputs
st.sidebar.header("User Input")
tickers = st.sidebar.multiselect(
    "Select stock(s):",
    ["AAPL", "GOOG", "MSFT", "AMZN", "TSLA"],
    default=["AAPL"]
)

start_date = st.sidebar.date_input("Start Date", value=pd.to_datetime("2015-01-01"))
end_date = st.sidebar.date_input("End Date", value=date.today())
forecast_years = st.sidebar.slider("Years of Prediction:", 1, 4, 1)

# ---------------------------
# Phase 2: Data Loading
# ---------------------------
@st.cache_data
def load_data(ticker):
    df = yf.download(ticker, start=start_date, end=end_date)
    df.reset_index(inplace=True)
    return df

all_data = {}
for ticker in tickers:
    all_data[ticker] = load_data(ticker)
    st.subheader(f"📥 Raw data for {ticker}")
    st.write(all_data[ticker].head())

# ---------------------------
# Phase 3: Visualization
# ---------------------------
for ticker in tickers:
    st.subheader(f"📊 Closing Price of {ticker}")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=all_data[ticker]['Date'], y=all_data[ticker]['Close'], name="Close Price"))
    fig.layout.update(title=f"{ticker} Closing Price", xaxis_rangeslider_visible=True)
    st.plotly_chart(fig, use_container_width=True)

# ---------------------------
# Phase 4: Forecasting
# ---------------------------
for ticker in tickers:
    st.subheader(f"🔮 Forecast for {ticker}")

    df_train = all_data[ticker][['Date', 'Close']].rename(columns={"Date": "ds", "Close": "y"})
    df_train['ds'] = pd.to_datetime(df_train['ds'])
    df_train['y'] = pd.to_numeric(df_train['y'], errors='coerce')
    df_train = df_train.dropna()

    st.write("✅ Training Data Preview", df_train.head())

    if df_train.empty:
        st.error(f"❌ No valid data available for {ticker}")
        continue

    model = Prophet()
    model.fit(df_train)

    future = model.make_future_dataframe(periods=forecast_years * 365)
    forecast = model.predict(future)

    st.write("📈 Forecast Data", forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail())

    # Plot forecast
    fig_forecast = plot_plotly(model, forecast)
    st.plotly_chart(fig_forecast, use_container_width=True)

# ---------------------------
# Phase 5: Conclusion
# ---------------------------
st.success("🎉 Analysis Completed! Select different stocks or dates from the sidebar to explore more.")
