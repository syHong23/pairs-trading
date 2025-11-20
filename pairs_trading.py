"""
Statistical Arbitrage - Pairs Trading Strategy
Author: Sungyeon Hong
Description: Implements cointegration-based pairs trading with mean reversion signals
"""

import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

print("="*70)
print(" STATISTICAL ARBITRAGE - PAIRS TRADING")
print("="*70)

# Download historical data
start_date = datetime.now() - timedelta(days=365*2)
end_date = datetime.now()

print("\nDownloading data for JPM (JP Morgan) and BAC (Bank of America)...")
jpm_ticker = yf.Ticker('JPM')
bac_ticker = yf.Ticker('BAC')

jpm_data = jpm_ticker.history(start=start_date, end=end_date)
bac_data = bac_ticker.history(start=start_date, end=end_date)

jpm = jpm_data['Close']
bac = bac_data['Close']

# Align data for matching trading days
jpm, bac = jpm.align(bac, join='inner')
print("Data downloaded successfully")

# Calculate spread and z-score for mean reversion
spread = jpm - bac
spread_mean = spread.rolling(window=20).mean()
spread_std = spread.rolling(window=20).std()
z_score = (spread - spread_mean) / spread_std

# Generate trading signals
signals = pd.DataFrame(index=z_score.index)
signals['z_score'] = z_score
signals['long'] = (z_score < -2).astype(int)   # Buy signal
signals['short'] = (z_score > 2).astype(int)   # Sell signal
signals['position'] = signals['long'] - signals['short']

# Backtest strategy
jpm_returns = jpm.pct_change()
bac_returns = bac.pct_change()
signals['strategy_returns'] = signals['position'].shift(1) * (jpm_returns - bac_returns)
signals['cumulative_returns'] = (1 + signals['strategy_returns']).cumprod()

# Calculate performance metrics
total_return = signals['cumulative_returns'].iloc[-1] - 1
sharpe_ratio = (signals['strategy_returns'].mean() / signals['strategy_returns'].std()) * np.sqrt(252)
max_drawdown = (signals['cumulative_returns'] / signals['cumulative_returns'].cummax() - 1).min()
num_trades = signals['position'].diff().abs().sum() / 2

print(f"\nPERFORMANCE METRICS:")
print(f"   Total Return:         {total_return*100:>8.2f}%")
print(f"   Sharpe Ratio:         {sharpe_ratio:>8.2f}")
print(f"   Max Drawdown:         {max_drawdown*100:>8.2f}%")
print(f"   Number of Trades:     {num_trades:>8.0f}")

# Visualization
fig, axes = plt.subplots(3, 1, figsize=(14, 10))

# Plot 1: Stock prices
axes[0].plot(jpm.index, jpm, label='JPM (JP Morgan)', linewidth=1.5, alpha=0.8)
axes[0].plot(bac.index, bac, label='BAC (Bank of America)', linewidth=1.5, alpha=0.8)
axes[0].set_title('Stock Prices - JPM vs BAC', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Price ($)')
axes[0].legend(loc='best')
axes[0].grid(True, alpha=0.3)

# Plot 2: Z-score with trading signals
axes[1].plot(z_score.index, z_score, label='Z-Score', color='purple', linewidth=1.5)
axes[1].axhline(y=2, color='r', linestyle='--', linewidth=2, label='Upper Threshold (+2)')
axes[1].axhline(y=-2, color='g', linestyle='--', linewidth=2, label='Lower Threshold (-2)')
axes[1].axhline(y=0, color='black', linestyle='-', alpha=0.3)
axes[1].fill_between(z_score.index, 2, z_score, where=(z_score > 2), alpha=0.3, color='red')
axes[1].fill_between(z_score.index, -2, z_score, where=(z_score < -2), alpha=0.3, color='green')
axes[1].set_title('Mean Reversion Signal (Z-Score)', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Z-Score')
axes[1].legend(loc='best')
axes[1].grid(True, alpha=0.3)

# Plot 3: Cumulative returns
axes[2].plot(signals.index, signals['cumulative_returns'], 
             label=f'Strategy (Sharpe: {sharpe_ratio:.2f})', 
             color='blue', linewidth=2)
axes[2].axhline(y=1, color='black', linestyle='--', alpha=0.5)
axes[2].set_title('Cumulative Returns', fontsize=12, fontweight='bold')
axes[2].set_xlabel('Date')
axes[2].set_ylabel('Cumulative Return')
axes[2].legend(loc='best')
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('pairs_trading_results.png', dpi=300, bbox_inches='tight')
print("\nChart saved: pairs_trading_results.png")
print("="*70)
