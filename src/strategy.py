import pandas as pd
from factors import momentum_factor, volatility_factor, mean_reversion_factor

def multi_factor_strategy(prices):

    momentum = momentum_factor(prices)
    volatility = volatility_factor(prices)
    mean_rev = mean_reversion_factor(prices)

    # Combine factors
    score = momentum + mean_rev - volatility

    signals = pd.DataFrame(index=prices.index, columns=prices.columns)

    signals[score > 0] = 1
    signals[score <= 0] = -1

    signals = signals.fillna(0)

    return signals