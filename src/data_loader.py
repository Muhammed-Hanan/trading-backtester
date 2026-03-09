import yfinance as yf
import pandas as pd

def load_price_data(tickers, start="2015-01-01", end="2024-01-01"):

    data = yf.download(tickers, start=start, end=end)["Close"]

    data = data.dropna()

    return data