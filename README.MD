# Quant Multi-Factor Trading Strategy

A quantitative trading research project implementing a multi-factor equity strategy using Python.

The project demonstrates portfolio construction, factor modeling, and realistic backtesting with transaction costs.

---

## Overview

This research explores a multi-factor model using three well-known predictors of asset returns:

- Momentum
- Volatility
- Mean Reversion

The strategy ranks stocks based on these factors and constructs a long-only portfolio of the strongest assets.

The goal is to test whether combining these factors produces superior risk-adjusted returns.

---

## Strategy Design

The model ranks assets daily using three signals.

### Momentum

Measures past performance:

momentum = price(t) / price(t-n)

Momentum is one of the strongest empirical anomalies in financial markets.

### Volatility

Higher volatility assets tend to produce lower risk-adjusted returns.

The strategy penalizes assets with high recent volatility.

### Mean Reversion

Assets that deviate strongly from their moving average may revert toward equilibrium.

---

## Portfolio Construction

Each day:

1. Assets are ranked using a combined factor score
2. Top-ranked assets receive long signals
3. Portfolio is equal-weighted across selected assets

---

## Backtesting Methodology

The backtester simulates realistic trading conditions.

Features include:

- Vectorized signal generation
- Multi-asset portfolio simulation
- Transaction cost modeling
- Portfolio rebalancing

Transaction cost assumption:

0.1% per trade.

---

## Risk Metrics

Strategy performance is evaluated using:

Sharpe Ratio  
Maximum Drawdown  
Cumulative Return

The Sharpe Ratio measures excess return per unit of risk.

---

## Results

### Equity Curve

![Equity Curve](results/equity_curve.png)

### Drawdown

![Drawdown](results/drawdown.png)

### Factor Behavior

![Factors](results/factor_performance.png)

---

## Technologies Used

Python  
Pandas  
NumPy  
Matplotlib  
yfinance

---

## Repository Structure

```
src/
    data_loader.py
    factors.py
    strategy.py
    backtester.py
    metrics.py
```

---

## Possible Improvements

Future extensions could include:

- Walk-forward optimization
- Machine learning alpha models
- Portfolio optimization
- Alternative data integration

---

## Author

Muhammed Hanan