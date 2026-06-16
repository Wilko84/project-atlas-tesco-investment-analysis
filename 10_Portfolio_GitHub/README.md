# Project Atlas - Tesco PLC Investment Analysis

## Project Overview

Project Atlas is a Python-based investment analysis project evaluating Tesco PLC's share price performance against the FTSE 100.

The project assesses whether Tesco outperformed the wider UK equity market and whether that outperformance was achieved with acceptable risk.

## Main Investment Question

Did Tesco outperform the FTSE 100, and was the outperformance justified after considering risk?

## Tools and Skills Used

- Python
- pandas
- matplotlib
- Financial return analysis
- Benchmark comparison
- Risk-adjusted performance analysis
- Drawdown and downside-risk analysis
- Investment interpretation
- Project documentation

## Analysis Period

The analysis covers the period from **2021-06-14 to 2026-06-11**, using **1,261 matched trading days**.

## Key Results

| Metric | Tesco | FTSE 100 |
|---|---:|---:|
| Total return | 105.37% | 44.18% |
| Annual compounded return | 15.47% | 7.59% |
| Annual volatility | 20.38% | 12.66% |
| Maximum drawdown | -34.34% | -13.43% |
| Downside volatility | 14.55% | 9.22% |
| Sortino-style ratio | 1.06 | 0.82 |

## Main Findings

Tesco materially outperformed the FTSE 100 over the sample period. Tesco generated a total return of 105.37%, compared with 44.18% for the FTSE 100.

However, Tesco's outperformance was not low-risk. Tesco had higher annual volatility, higher downside volatility, and a much deeper maximum drawdown than the FTSE 100.

Despite this higher risk, Tesco's stronger compounded return produced better risk-adjusted and downside-adjusted outcomes over the period analysed.

## Final Investment Conclusion

Tesco strongly outperformed the FTSE 100, and the additional risk was compensated by superior long-term performance. However, this outperformance required investors to tolerate higher volatility, deeper drawdowns, and greater stock-specific risk.

## Project Structure

```text
Project Atlas/
|
|-- 01_Python_Scripts/
|-- 02_Raw_Data/
|-- 03_Processed_Data/
|-- 04_Excel_Models/
|-- 05_Visual_Outputs/
|-- 06_Dashboards/
|-- 07_Reports/
|-- 08_Documentation/
|-- 09_Phase_Outputs/
|-- 10_Portfolio_GitHub/
|-- 11_Phase11_GitHub_Refactor_and_Portfolio_Presentation/
```

## Key Python Scripts

- `stock_downloader.py` - downloads and prepares stock market data
- `return_analysis.py` - calculates Tesco return performance
- `visual_analysis_reporting.py` - creates visual return analysis outputs
- `benchmark_comparison_analysis.py` - compares Tesco against the FTSE 100
- `risk_adjusted_performance_analysis.py` - calculates volatility, beta, correlation, tracking error, and information ratio
- `risk_drawdown_downside_analysis.py` - analyses maximum drawdown, downside volatility, and Sortino-style performance
- `final_investment_report_storyline.py` - creates the final investment report and project storyline

## Skills Demonstrated

This project demonstrates the ability to:

- Build a structured Python financial analysis project
- Clean, process, and analyse market data
- Compare stock performance against a benchmark
- Calculate and interpret financial risk measures
- Produce charts and investment reports
- Communicate investment findings clearly
- Prepare a project for portfolio and GitHub presentation

## Limitations

The analysis is based on historical market data and does not guarantee future performance. It focuses on market-price performance rather than full fundamental valuation. A wider analysis could include Tesco's financial statements, dividend policy, sector peers, and forward-looking valuation.

## Author

Tom Wilkinson
