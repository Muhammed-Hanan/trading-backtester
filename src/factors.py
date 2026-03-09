import pandas as pd

def momentum_factor(prices, lookback=90):

    momentum = prices.pct_change(lookback)

    return momentum


def volatility_factor(prices, window=30):

    vol = prices.pct_change().rolling(window).std()

    return vol


def mean_reversion_factor(prices, window=20):

    ma = prices.rolling(window).mean()

    deviation = prices - ma

    return -deviation