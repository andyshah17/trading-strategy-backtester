import yfinance as yf
import pandas as pd

def run_backtest(ticker, start="2020-01-01", end="2025-01-01", short_window=20, long_window=50):
    # Pull data
    data = yf.download(ticker, start=start, end=end)
    
    if data.empty:
        print(f"No data found for {ticker} — check the ticker symbol.")
        return None

    # Moving averages
    data["SMA_short"] = data["Close"].rolling(window=short_window).mean()
    data["SMA_long"] = data["Close"].rolling(window=long_window).mean()

    # Signal and positions
    data["Signal"] = 0
    data.loc[data["SMA_short"] > data["SMA_long"], "Signal"] = 1
    data["Position"] = data["Signal"].diff()

    # Returns
    data["Daily_Return"] = data["Close"].pct_change()
    data["Strategy_Return"] = data["Daily_Return"] * data["Signal"].shift(1)
    data["Cumulative_Market"] = (1 + data["Daily_Return"]).cumprod()
    data["Cumulative_Strategy"] = (1 + data["Strategy_Return"]).cumprod()

    market_return = data["Cumulative_Market"].iloc[-1] - 1
    strategy_return = data["Cumulative_Strategy"].iloc[-1] - 1

    sharpe_ratio = (data["Strategy_Return"].mean() / data["Strategy_Return"].std()) * (252 ** 0.5)

    rolling_max_strategy = data["Cumulative_Strategy"].cummax()
    drawdown_strategy = (data["Cumulative_Strategy"] - rolling_max_strategy) / rolling_max_strategy
    max_drawdown_strategy = drawdown_strategy.min()

    rolling_max_market = data["Cumulative_Market"].cummax()
    drawdown_market = (data["Cumulative_Market"] - rolling_max_market) / rolling_max_market
    max_drawdown_market = drawdown_market.min()

    # Package results into a dictionary so we can compare multiple tickers later
    results = {
        "ticker": ticker,
        "market_return": market_return,
        "strategy_return": strategy_return,
        "sharpe_ratio": sharpe_ratio,
        "strategy_max_drawdown": max_drawdown_strategy,
        "market_max_drawdown": max_drawdown_market,
        "total_trades": len(data[data["Position"] != 0])
    }

    return results, data


if __name__ == "__main__":
    ticker = input("Enter a stock ticker (e.g., AAPL, TSLA, NVDA): ").upper()
    results, data = run_backtest(ticker)

    if results:
        print(f"\n--- Results for {results['ticker']} ---")
        print(f"Buy & Hold Return: {results['market_return']:.2%}")
        print(f"Strategy Return: {results['strategy_return']:.2%}")
        print(f"Sharpe Ratio: {results['sharpe_ratio']:.2f}")
        print(f"Strategy Max Drawdown: {results['strategy_max_drawdown']:.2%}")
        print(f"Buy & Hold Max Drawdown: {results['market_max_drawdown']:.2%}")
        print(f"Total Trades: {results['total_trades']}")