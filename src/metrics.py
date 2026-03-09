import numpy as np

def performance_metrics(returns):

    sharpe = np.sqrt(252) * returns.mean() / returns.std()

    cumulative_return = (1 + returns).prod() - 1

    equity = (1 + returns).cumprod()

    drawdown = equity / equity.cummax() - 1

    max_drawdown = drawdown.min()

    print("Performance Metrics")
    print("-------------------")
    print("Sharpe Ratio:", round(sharpe,2))
    print("Total Return:", round(cumulative_return*100,2), "%")
    print("Max Drawdown:", round(max_drawdown*100,2), "%")