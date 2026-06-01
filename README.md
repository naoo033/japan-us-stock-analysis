# Japan vs US Stock Market Analysis (2023-2024)

Comparative analysis of Japanese and US stocks using Python.

## Charts

### Price Performance (Normalized)
![Stock Performance](stock_comparison.png)

### FX-Adjusted Performance
![FX Adjusted](stock_comparison_fx.png)

## Key Findings
- Tesla delivered the highest return (+286%) but also the highest risk (58.3% volatility)
- Japanese stocks (Toyota, Sony) showed lower volatility and low correlation with US stocks
- Sony surged in early 2024 driven by strong PS5 sales and better-than-expected earnings
- Apple showed the most stable growth with the lowest volatility (21.4%) among the four
- USD-adjusted returns for Japanese stocks were notably lower due to yen depreciation in 2023-2024
- Tesla's best single day: +21.92% on 2024-10-24 (earnings beat expectations)

## Analysis Includes
- Normalized price comparison
- Total return & annualized volatility
- Sharpe Ratio (risk-adjusted return)
- FX-adjusted performance (JPY → USD)
- SQL window functions: daily returns, top gainers ranking

## Tech Stack
Python, pandas, matplotlib, yfinance, SQLite

## How to Run
pip install yfinance pandas matplotlib seaborn
python stock_analysis.py
python sql_practice.py
