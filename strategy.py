import yfinance as yf
import pandas as pd

# Pull the data
ticker = "AAPL"
data = yf.download(ticker, start="2020-01-01", end="2025-01-01")

# Calculate moving averages
data["SMA_20"] = data["Close"].rolling(window=20).mean()
data["SMA_50"] = data["Close"].rolling(window=50).mean()

# Generate signal: 1 = we're "in" the trade (bullish), 0 = we're out
data["Signal"] = 0
data.loc[data["SMA_20"] > data["SMA_50"], "Signal"] = 1

# Position changes tell us the actual buy/sell moments
data["Position"] = data["Signal"].diff()
# Position == 1 means a BUY just happened (crossed upward)
# Position == -1 means a SELL just happened (crossed downward)

# Print the days where a trade would have happened
trades = data[data["Position"] != 0]
print(trades[["Close", "SMA_20", "SMA_50", "Position"]])
print(f"\nTotal trades: {len(trades)}")

# --- Performance calculation ---

# Daily return of just holding the stock (buy and hold)
data["Daily_Return"] = data["Close"].pct_change()

# Strategy return: we only "earn" the daily return on days we were in the trade (Signal == 1)
# We shift Signal by 1 because we act on yesterday's signal, not today's (no lookahead bias)
data["Strategy_Return"] = data["Daily_Return"] * data["Signal"].shift(1)

# Cumulative growth of $1 invested, for both approaches
data["Cumulative_Market"] = (1 + data["Daily_Return"]).cumprod()
data["Cumulative_Strategy"] = (1 + data["Strategy_Return"]).cumprod()

# Final returns
market_return = data["Cumulative_Market"].iloc[-1] - 1
strategy_return = data["Cumulative_Strategy"].iloc[-1] - 1

# Sharpe ratio: average return divided by volatility, annualized (252 trading days/year)
# This measures return PER UNIT OF RISK, not just raw return
sharpe_ratio = (data["Strategy_Return"].mean() / data["Strategy_Return"].std()) * (252 ** 0.5)

# Max drawdown: the worst peak-to-trough drop the strategy experienced
rolling_max = data["Cumulative_Strategy"].cummax()
drawdown = (data["Cumulative_Strategy"] - rolling_max) / rolling_max
max_drawdown = drawdown.min()

print(f"\nBuy & Hold Return: {market_return:.2%}")
print(f"Strategy Return: {strategy_return:.2%}")
print(f"Sharpe Ratio: {sharpe_ratio:.2f}")
print(f"Max Drawdown: {max_drawdown:.2%}")

# Buy & Hold drawdown, calculated the same way as the strategy's
rolling_max_market = data["Cumulative_Market"].cummax()
drawdown_market = (data["Cumulative_Market"] - rolling_max_market) / rolling_max_market
max_drawdown_market = drawdown_market.min()

print(f"Buy & Hold Max Drawdown: {max_drawdown_market:.2%}")