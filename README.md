# Statistical Arbitrage - Pairs Trading

A quantitative trading strategy implementation using cointegration-based pairs trading with mean reversion signals.

## Overview

This project implements a statistical arbitrage strategy that identifies trading opportunities between two correlated stocks (JPM and BAC). The strategy uses z-score normalization to detect mean reversion patterns and generates buy/sell signals when the spread deviates significantly from its historical mean.

## Features

- **Cointegration Analysis**: Identifies pairs of stocks with stable long-term relationships
- **Mean Reversion Signals**: Uses z-score thresholds (±2σ) for entry/exit points
- **Automated Backtesting**: Evaluates strategy performance over 2-year historical data
- **Performance Metrics**: Calculates Sharpe ratio, maximum drawdown, and total returns
- **Visualization**: Generates comprehensive charts for price movement, signals, and returns

## Installation

```bash
pip install yfinance pandas numpy matplotlib scipy
```

## Usage

```bash
python pairs_trading.py
```

## Results

The strategy generates three key visualizations:

1. **Stock Price Comparison**: Historical prices of both stocks
2. **Trading Signals**: Z-score with entry/exit thresholds
3. **Cumulative Returns**: Strategy performance over time

### Performance Metrics

- **Total Return**: 0.69%
- **Sharpe Ratio**: 0.08
- **Max Drawdown**: -11.12%
- **Number of Trades**: 30

## Technical Stack

- **Python 3.x**
- **Data Processing**: pandas, numpy
- **Statistical Analysis**: scipy
- **Visualization**: matplotlib
- **Market Data**: yfinance (Yahoo Finance API)

## Methodology

1. Download 2-year historical data for JPM and BAC
2. Calculate spread and rolling statistics (20-day window)
3. Generate z-score for mean reversion detection
4. Execute trades when z-score crosses ±2σ thresholds
5. Calculate performance metrics and visualize results

## Author

Sungyeon Hong - [LinkedIn](https://www.linkedin.com/in/sungyeon-hong/) | [GitHub](https://github.com/yourusername)

## License

This project is for educational and portfolio demonstration purposes.
