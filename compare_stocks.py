from backtester import run_backtest
import pandas as pd

# List of tickers to compare — mix of stable and volatile stocks tells a better story
tickers = ["AAPL", "TSLA", "NVDA", "KO", "GME"]

all_results = []

for ticker in tickers:
    result, data = run_backtest(ticker)
    if result:
        all_results.append(result)

# Turn the list of dictionaries into a clean table
comparison_df = pd.DataFrame(all_results)
comparison_df = comparison_df.set_index("ticker")

# Format for readability
comparison_df["market_return"] = comparison_df["market_return"].apply(lambda x: f"{x:.2%}")
comparison_df["strategy_return"] = comparison_df["strategy_return"].apply(lambda x: f"{x:.2%}")
comparison_df["sharpe_ratio"] = comparison_df["sharpe_ratio"].apply(lambda x: f"{x:.2f}")
comparison_df["strategy_max_drawdown"] = comparison_df["strategy_max_drawdown"].apply(lambda x: f"{x:.2%}")
comparison_df["market_max_drawdown"] = comparison_df["market_max_drawdown"].apply(lambda x: f"{x:.2%}")

print(comparison_df)