import pandas as pd
import numpy as np

def backtest(prices, signals, transaction_cost=0.001):

    returns = prices.pct_change()

    shifted_signals = signals.shift(1)

    strategy_returns = returns * shifted_signals

    turnover = signals.diff().abs()

    costs = turnover * transaction_cost

    strategy_returns = strategy_returns - costs

    portfolio_returns = strategy_returns.mean(axis=1)

    cumulative_returns = (1 + portfolio_returns).cumprod()

    return portfolio_returns, cumulative_returns