import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ===== データ取得 =====
tickers = {
    "Toyota (JP)": "TM",
    "Sony (JP)": "SONY",
    "Apple (US)": "AAPL",
    "Tesla (US)": "TSLA"
}

print("Downloading data...")
prices = pd.DataFrame()

for name, ticker in tickers.items():
    df = yf.download(ticker, start="2023-01-01", end="2024-12-31", auto_adjust=True)
    
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    prices[name] = df["Close"]
    print(f" {name}: {len(df)} days loaded")

# ===== 正規化（基準を100に統一） =====
normalized = (prices / prices.iloc[0]) * 100

# ===== グラフ =====
plt.figure(figsize=(12, 6))
for col in normalized.columns:
    plt.plot(normalized.index, normalized[col], label=col)

print("\n===== Performance Summary =====")

# 総リターン
total_return = (prices.iloc[-1] / prices.iloc[0] - 1) * 100
print("\nTotal Return (2023-2024):")
for name, ret in total_return.items():
    print(f"  {name}: {ret:.1f}%")

# ボラティリティ（リスク）
daily_returns = prices.pct_change().dropna()
volatility = daily_returns.std() * (252 ** 0.5) * 100
print("\nAnnual Volatility (Risk):")
for name, vol in volatility.items():
    print(f"  {name}: {vol:.1f}%")

# 相関
print("\nCorrelation Matrix:")
print(daily_returns.corr().round(2))

plt.title("Japan vs US Stock Performance (2023-2024)", fontsize=14)
plt.xlabel("Date")
plt.ylabel("Normalized Price (Base = 100)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("stock_comparison.png")
plt.show()

print("\nDone! Chart saved as stock_comparison.png")

# ===== 数値分析 =====
