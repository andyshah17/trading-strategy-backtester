# Trading Strategy Backtester

A Python backtesting engine that tests an SMA (Simple Moving Average) crossover
strategy against real historical stock data, comparing strategy performance to
a buy-and-hold baseline across risk-adjusted metrics.

## Tech Stack
- Python
- pandas
- yfinance (historical market data)

## Features
- Configurable SMA crossover strategy (adjustable short/long window lengths)
- Computes cumulative strategy return, buy-and-hold return, Sharpe ratio, max
  drawdown (both strategy and buy-and-hold), and total trade count
- Multi-stock comparison mode (`compare_stocks.py`): runs the backtest across
  a list of tickers and prints a side-by-side performance table
- Reusable, function-based design (`run_backtest()`) that returns a results
  dictionary, making it straightforward to extend with new strategies or tickers

## Setup & Run

```
pip install yfinance pandas
python backtester.py       # single-ticker interactive backtest
python compare_stocks.py   # multi-ticker comparison table
```

## Design Notes & Key Finding
Backtesting the SMA(20/50) crossover strategy against buy-and-hold (2020–2025)
shows a consistent tradeoff: the strategy underperforms buy-and-hold during
strong sustained bull runs (e.g. AAPL) but reduces max drawdown by avoiding
extended downtrends. This isn't a flaw in the implementation — it's the same
tension real trend-following strategies navigate between capturing upside and
managing downside risk. The Sharpe ratio is reported alongside raw return
specifically because it normalizes for that risk, rather than judging the
strategy on return alone.

Signals are executed on a one-day lag (`Signal.shift(1)`) so the strategy only
acts on the previous day's confirmed signal, avoiding lookahead bias in the
backtest.

## Possible Next Steps
- Add a second strategy type (e.g., RSI mean-reversion) to compare against
  the SMA crossover baseline
- Persist backtest results to a small SQL database instead of recomputing
  on every run
- Add a lightweight dashboard (e.g. Streamlit) for interactive comparison