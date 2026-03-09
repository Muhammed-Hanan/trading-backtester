import matplotlib.pyplot as plt

from src.data_loader import load_price_data
from src.strategy import multi_factor_strategy
from src.backtester import backtest
from src.metrics import performance_metrics


tickers = [
    "AAPL",
    "MSFT",
    "GOOGL",
    "AMZN",
    "META",
    "NVDA",
    "TSLA"
]


prices = load_price_data(tickers)

signals = multi_factor_strategy(prices)

returns, cumulative = backtest(prices, signals)

performance_metrics(returns)


plt.figure(figsize=(12,6))

plt.plot(cumulative)

plt.title("Quant Multi-Factor Strategy")

plt.xlabel("Date")

plt.ylabel("Portfolio Value")

plt.show()

plt.figure(figsize=(12,6))
plt.plot(cumulative)
plt.title("Strategy Equity Curve")
plt.xlabel("Date")
plt.ylabel("Portfolio Value")

plt.savefig("results/equity_curve.png")

momentum = prices.pct_change(90)

momentum.mean(axis=1).plot(title="Momentum Factor Strength")

plt.savefig("results/factor_performance.png")