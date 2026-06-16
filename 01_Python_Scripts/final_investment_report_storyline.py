# ------------------------------------------------------------
# PROJECT ATLAS - PHASE 10
# Final Investment Report and Project Storyline
# ------------------------------------------------------------

from pathlib import Path
import pandas as pd


# ------------------------------------------------------------
# 1. SET UP FILE PATHS
# ------------------------------------------------------------

# Main project folder
project_folder = Path.cwd()

# Output folder for Phase 10
output_folder = project_folder / "09_Phase_Outputs/Phase_10_Final_Investment_Report"

# Create the folder if it does not already exist
output_folder.mkdir(exist_ok=True)


# ------------------------------------------------------------
# 2. STORE VERIFIED PROJECT RESULTS
# ------------------------------------------------------------

# These figures come from the completed and verified earlier phases.
# We are storing them in one dictionary so the report is easy to build.

results = {
    "period_start": "2021-06-14",
    "period_end": "2026-06-11",
    "matched_trading_days": 1261,

    "tesco_total_return": 105.37,
    "ftse_total_return": 44.18,

    "tesco_annual_compounded_return": 15.47,
    "ftse_annual_compounded_return": 7.59,

    "tesco_annual_volatility": 20.38,
    "ftse_annual_volatility": 12.66,

    "volatility_ratio": 1.61,
    "tesco_beta": 0.57,
    "tesco_ftse_correlation": 0.35,

    "annual_active_return": 8.35,
    "annual_tracking_error": 19.84,
    "information_ratio": 0.42,

    "tesco_return_to_volatility": 0.76,
    "ftse_return_to_volatility": 0.60,

    "tesco_max_drawdown": -34.34,
    "tesco_max_drawdown_date": "2022-10-12",

    "ftse_max_drawdown": -13.43,
    "ftse_max_drawdown_date": "2025-04-09",

    "tesco_downside_volatility": 14.55,
    "ftse_downside_volatility": 9.22,

    "tesco_sortino_style_ratio": 1.06,
    "ftse_sortino_style_ratio": 0.82,
}


# ------------------------------------------------------------
# 3. CREATE EXECUTIVE SUMMARY
# ------------------------------------------------------------

executive_summary = f"""
PROJECT ATLAS - FINAL EXECUTIVE SUMMARY

This project analysed Tesco PLC's share price performance against the FTSE 100 over the period from {results["period_start"]} to {results["period_end"]}, using {results["matched_trading_days"]} matched trading days.

Tesco produced a total return of {results["tesco_total_return"]:.2f}%, compared with {results["ftse_total_return"]:.2f}% for the FTSE 100. On an annual compounded basis, Tesco returned {results["tesco_annual_compounded_return"]:.2f}% per year, while the FTSE 100 returned {results["ftse_annual_compounded_return"]:.2f}% per year.

The analysis shows that Tesco materially outperformed the FTSE 100 in absolute return terms. However, this stronger return was accompanied by higher volatility and greater downside risk. Tesco's annual volatility was {results["tesco_annual_volatility"]:.2f}%, compared with {results["ftse_annual_volatility"]:.2f}% for the FTSE 100. Tesco also experienced a much deeper maximum drawdown of {results["tesco_max_drawdown"]:.2f}% on {results["tesco_max_drawdown_date"]}, compared with the FTSE 100's maximum drawdown of {results["ftse_max_drawdown"]:.2f}% on {results["ftse_max_drawdown_date"]}.

Despite this higher risk, Tesco's stronger compounded return produced better risk-adjusted and downside-adjusted outcomes over the sample period. Tesco achieved a return-to-volatility ratio of {results["tesco_return_to_volatility"]:.2f}, compared with {results["ftse_return_to_volatility"]:.2f} for the FTSE 100. Tesco's Sortino-style ratio was also higher at {results["tesco_sortino_style_ratio"]:.2f}, compared with {results["ftse_sortino_style_ratio"]:.2f} for the FTSE 100.

Overall, the project concludes that Tesco's outperformance was meaningful and was compensated by stronger long-term returns, but it was not low-risk outperformance. Investors would have needed to tolerate materially higher volatility, stock-specific risk, and deeper drawdowns to benefit from Tesco's superior performance.
""".strip()


# ------------------------------------------------------------
# 4. CREATE FULL FINAL INVESTMENT REPORT IN MARKDOWN
# ------------------------------------------------------------

final_report = f"""
# Project Atlas - Final Investment Report

## 1. Executive Summary

This report evaluates Tesco PLC's investment performance against the FTSE 100 over the period from **{results["period_start"]} to {results["period_end"]}**, using **{results["matched_trading_days"]} matched trading days**.

Tesco significantly outperformed the FTSE 100 in total return terms. Over the sample period, Tesco generated a total return of **{results["tesco_total_return"]:.2f}%**, compared with **{results["ftse_total_return"]:.2f}%** for the FTSE 100. On an annual compounded basis, Tesco returned **{results["tesco_annual_compounded_return"]:.2f}%**, while the FTSE 100 returned **{results["ftse_annual_compounded_return"]:.2f}%**.

However, this outperformance came with higher risk. Tesco had higher volatility, higher downside volatility, and a deeper maximum drawdown than the FTSE 100. The key judgement is therefore not simply that Tesco outperformed, but that its outperformance was achieved with materially higher risk.

The final conclusion is that Tesco delivered strong and meaningful outperformance versus the FTSE 100 over the analysis period, and this higher return appears to have compensated investors for the additional risk taken.

---

## 2. Project Objective

The objective of Project Atlas was to build a professional Python-based investment analysis project that evaluates Tesco PLC from a performance, benchmark, and risk perspective.

The project aimed to answer one central investment question:

**Did Tesco outperform the FTSE 100, and was that outperformance achieved with acceptable risk?**

To answer this, the project analysed:

- Tesco's standalone return performance
- Tesco's performance relative to the FTSE 100
- Volatility, beta, correlation, and tracking error
- Risk-adjusted performance
- Maximum drawdown and downside-risk exposure
- Final investment interpretation

---

## 3. Dataset and Methodology

The analysis used daily market data for Tesco PLC and the FTSE 100 over the period from **{results["period_start"]} to {results["period_end"]}**.

The final matched dataset contained **{results["matched_trading_days"]} trading days**.

The project used Python to calculate and visualise:

- Daily returns
- Cumulative returns
- Normalised £100 investment performance
- Total return
- Annual compounded return
- Volatility
- Beta
- Correlation
- Tracking error
- Information ratio
- Maximum drawdown
- Downside volatility
- Sortino-style ratio

This allowed the analysis to move beyond simple return comparison and evaluate whether Tesco's outperformance was attractive after considering risk.

---

## 4. Tesco Standalone Performance

Tesco delivered a strong absolute return over the sample period. A £100 investment in Tesco grew to approximately **£205.37**, representing a total return of **{results["tesco_total_return"]:.2f}%**.

Tesco's annual compounded return was **{results["tesco_annual_compounded_return"]:.2f}%**, which indicates strong long-term performance across the period analysed.

This standalone performance suggests that Tesco created substantial shareholder value over the period. However, standalone return is not enough to judge investment quality because it does not show whether the return was strong relative to the wider market or whether the risk taken was acceptable.

---

## 5. Benchmark Comparison Against the FTSE 100

Tesco materially outperformed the FTSE 100.

Tesco's total return was **{results["tesco_total_return"]:.2f}%**, compared with **{results["ftse_total_return"]:.2f}%** for the FTSE 100. This means Tesco generated a much higher cumulative return than the benchmark.

On an annual compounded basis, Tesco returned **{results["tesco_annual_compounded_return"]:.2f}%**, compared with **{results["ftse_annual_compounded_return"]:.2f}%** for the FTSE 100.

This shows that Tesco's outperformance was not only visible in cumulative terms, but also persisted when returns were annualised. The benchmark comparison therefore supports the conclusion that Tesco was a strong relative performer over the sample period.

---

## 6. Risk-Adjusted Performance

Tesco's stronger return came with higher volatility.

Tesco's annual volatility was **{results["tesco_annual_volatility"]:.2f}%**, compared with **{results["ftse_annual_volatility"]:.2f}%** for the FTSE 100. Tesco's volatility was therefore around **{results["volatility_ratio"]:.2f} times** the volatility of the benchmark.

Despite this, Tesco produced a stronger return-to-volatility ratio of **{results["tesco_return_to_volatility"]:.2f}**, compared with **{results["ftse_return_to_volatility"]:.2f}** for the FTSE 100.

Tesco's beta against the FTSE 100 was **{results["tesco_beta"]:.2f}**, while its correlation with the benchmark was **{results["tesco_ftse_correlation"]:.2f}**. This suggests that Tesco's return pattern was not strongly driven by broad FTSE 100 market movements. Instead, a meaningful part of Tesco's risk and return appears to have been stock-specific.

The information ratio was **{results["information_ratio"]:.2f}**, based on an annual active return of **{results["annual_active_return"]:.2f}%** and annual tracking error of **{results["annual_tracking_error"]:.2f}%**. This indicates that Tesco generated positive active return relative to the FTSE 100, but with meaningful active risk.

Overall, the risk-adjusted evidence supports a balanced conclusion: Tesco outperformed strongly, but investors were exposed to higher volatility and stock-specific risk.

---

## 7. Drawdown and Downside Risk

The downside-risk analysis shows that Tesco had a deeper and more severe drawdown profile than the FTSE 100.

Tesco's maximum drawdown was **{results["tesco_max_drawdown"]:.2f}%**, occurring on **{results["tesco_max_drawdown_date"]}**. By comparison, the FTSE 100's maximum drawdown was **{results["ftse_max_drawdown"]:.2f}%**, occurring on **{results["ftse_max_drawdown_date"]}**.

Tesco also had higher annual downside volatility of **{results["tesco_downside_volatility"]:.2f}%**, compared with **{results["ftse_downside_volatility"]:.2f}%** for the FTSE 100.

This means Tesco's outperformance was not achieved smoothly. Investors would have experienced larger losses from previous peaks and greater downside fluctuation.

However, Tesco's Sortino-style ratio was **{results["tesco_sortino_style_ratio"]:.2f}**, compared with **{results["ftse_sortino_style_ratio"]:.2f}** for the FTSE 100. This suggests that Tesco's stronger compounded return compensated investors for the additional downside risk over the sample period.

---

## 8. Final Investment Interpretation

The evidence from Project Atlas supports the conclusion that Tesco delivered strong investment performance relative to the FTSE 100.

Tesco outperformed the benchmark in total return and annual compounded return terms. It also produced stronger return-to-volatility and Sortino-style ratios, suggesting that the additional risk was rewarded over the period analysed.

However, the project also shows that Tesco was not a low-risk investment. Tesco had higher volatility, higher downside volatility, a much deeper maximum drawdown, and meaningful active risk relative to the FTSE 100.

The final investment judgement is therefore:

**Tesco was a strong outperformer versus the FTSE 100 over the sample period, and its additional risk was compensated by superior long-term performance. However, this outperformance required investors to tolerate materially higher volatility, deeper drawdowns, and greater stock-specific risk.**

---

## 9. Limitations

This project provides useful investment insight, but it has several limitations.

First, the analysis is based on historical market data. Past performance does not guarantee future returns.

Second, the project focuses on market-price performance rather than a full fundamental valuation of Tesco. It does not directly analyse Tesco's financial statements, competitive position, dividend policy, or future earnings expectations.

Third, the analysis compares Tesco only against the FTSE 100. A broader comparison could include sector peers, food retailers, consumer staples indices, or international benchmarks.

Fourth, the risk analysis uses historical volatility, beta, correlation, tracking error, drawdown, and downside volatility. These are useful measures, but they cannot capture every type of investment risk.

Finally, the results depend on the selected sample period from **{results["period_start"]} to {results["period_end"]}**. A different start or end date could produce different conclusions.

---

## 10. Overall Conclusion

Project Atlas shows that Tesco PLC delivered substantial outperformance versus the FTSE 100 over the analysis period.

Tesco generated a total return of **{results["tesco_total_return"]:.2f}%**, compared with **{results["ftse_total_return"]:.2f}%** for the FTSE 100. Tesco also achieved a higher annual compounded return, stronger return-to-volatility ratio, and stronger Sortino-style ratio.

The key investment conclusion is that Tesco's outperformance was meaningful and risk-compensated, but not low-risk. Investors were rewarded for holding Tesco, but they also had to accept higher volatility, deeper drawdowns, and greater stock-specific exposure.

This makes Tesco a clear example of an investment that delivered superior historical performance, but only for investors willing to tolerate a higher-risk return path.
""".strip()


# ------------------------------------------------------------
# 5. CREATE GITHUB / PORTFOLIO PROJECT STORYLINE
# ------------------------------------------------------------

github_storyline = f"""
# Project Atlas - Tesco PLC Investment Analysis

## Project Overview

Project Atlas is a Python-based investment analysis project assessing Tesco PLC's share price performance against the FTSE 100.

The project analyses whether Tesco outperformed the wider UK market and whether that outperformance was achieved with acceptable risk.

## Main Investment Question

Did Tesco outperform the FTSE 100, and was the outperformance justified after considering risk?

## Tools Used

- Python
- pandas
- matplotlib
- CSV data processing
- Financial return analysis
- Benchmark comparison
- Risk-adjusted performance analysis
- Drawdown and downside-risk analysis

## Analysis Period

The analysis covers the period from **{results["period_start"]} to {results["period_end"]}**, using **{results["matched_trading_days"]} matched trading days**.

## Key Results

| Metric | Tesco | FTSE 100 |
|---|---:|---:|
| Total return | {results["tesco_total_return"]:.2f}% | {results["ftse_total_return"]:.2f}% |
| Annual compounded return | {results["tesco_annual_compounded_return"]:.2f}% | {results["ftse_annual_compounded_return"]:.2f}% |
| Annual volatility | {results["tesco_annual_volatility"]:.2f}% | {results["ftse_annual_volatility"]:.2f}% |
| Maximum drawdown | {results["tesco_max_drawdown"]:.2f}% | {results["ftse_max_drawdown"]:.2f}% |
| Downside volatility | {results["tesco_downside_volatility"]:.2f}% | {results["ftse_downside_volatility"]:.2f}% |
| Sortino-style ratio | {results["tesco_sortino_style_ratio"]:.2f} | {results["ftse_sortino_style_ratio"]:.2f} |

## Key Interpretation

Tesco strongly outperformed the FTSE 100 over the sample period. However, this stronger performance came with higher volatility, higher downside volatility, and a deeper maximum drawdown.

The project concludes that Tesco's outperformance was meaningful and risk-compensated, but not low-risk.

## Skills Demonstrated

This project demonstrates:

- Python scripting for financial analysis
- Data cleaning and preparation
- Daily return calculation
- Cumulative return analysis
- Benchmark comparison
- Volatility analysis
- Beta and correlation analysis
- Tracking error and information ratio calculation
- Drawdown analysis
- Downside-risk analysis
- Investment interpretation
- Professional project documentation

## Final Conclusion

Tesco was a strong outperformer versus the FTSE 100 over the period analysed. The additional risk was compensated by superior long-term performance, but investors needed to tolerate materially higher volatility, deeper drawdowns, and greater stock-specific risk.
""".strip()


# ------------------------------------------------------------
# 6. CREATE PHASE 10 HANDOVER NOTE
# ------------------------------------------------------------

handover_note = f"""
PROJECT ATLAS - PHASE 10 HANDOVER NOTE

PHASE COMPLETED
Phase 10 - Final Investment Report and Project Storyline

PURPOSE
Create a professional final investment report and project storyline that summarises Tesco's standalone performance, benchmark comparison, risk-adjusted performance, and downside-risk assessment.

SCRIPT USED
01_Python_Scripts/final_investment_report_storyline.py

OUTPUT FOLDER CREATED
09_Phase_Outputs/Phase_10_Final_Investment_Report

OUTPUT FILES CREATED
1. 09_Phase_Outputs/Phase_10_Final_Investment_Report/tesco_final_executive_summary.txt
2. 09_Phase_Outputs/Phase_10_Final_Investment_Report/tesco_final_investment_report.md
3. 09_Phase_Outputs/Phase_10_Final_Investment_Report/tesco_project_storyline_for_github.md
4. 09_Phase_Outputs/Phase_10_Final_Investment_Report/tesco_phase10_handover_note.txt
5. 09_Phase_Outputs/Phase_10_Final_Investment_Report/tesco_phase10_file_checklist.csv

KEY CONCLUSION
Tesco strongly outperformed the FTSE 100 over the sample period. Tesco generated a total return of {results["tesco_total_return"]:.2f}% compared with {results["ftse_total_return"]:.2f}% for the FTSE 100. Tesco also achieved a stronger annual compounded return, return-to-volatility ratio, and Sortino-style ratio.

However, Tesco's outperformance came with higher volatility, higher downside volatility, greater active risk, and a deeper maximum drawdown. The final investment judgement is that Tesco's outperformance was meaningful and risk-compensated, but not low-risk.

IMPORTANT FOLDER STRUCTURE NOTE
Do not rename existing folders yet. Folder cleanup should be left until the final project structure and GitHub refactor phase.

NEXT RECOMMENDED PHASE
Phase 11 - Final Project Structure, GitHub Refactor, and Portfolio Presentation
""".strip()


# ------------------------------------------------------------
# 7. SAVE OUTPUT FILES
# ------------------------------------------------------------

executive_summary_path = output_folder / "tesco_final_executive_summary.txt"
final_report_path = output_folder / "tesco_final_investment_report.md"
github_storyline_path = output_folder / "tesco_project_storyline_for_github.md"
handover_note_path = output_folder / "tesco_phase10_handover_note.txt"
file_checklist_path = output_folder / "tesco_phase10_file_checklist.csv"

executive_summary_path.write_text(executive_summary, encoding="utf-8")
final_report_path.write_text(final_report, encoding="utf-8")
github_storyline_path.write_text(github_storyline, encoding="utf-8")
handover_note_path.write_text(handover_note, encoding="utf-8")


# ------------------------------------------------------------
# 8. CREATE FILE CHECKLIST
# ------------------------------------------------------------

files_to_check = {
    "tesco_final_executive_summary.txt": executive_summary_path.exists(),
    "tesco_final_investment_report.md": final_report_path.exists(),
    "tesco_project_storyline_for_github.md": github_storyline_path.exists(),
    "tesco_phase10_handover_note.txt": handover_note_path.exists(),
    "tesco_phase10_file_checklist.csv": file_checklist_path.exists(),
}

file_checklist = pd.DataFrame(
    list(files_to_check.items()),
    columns=["File", "Created"]
)

file_checklist.to_csv(file_checklist_path, index=False)


# ------------------------------------------------------------
# 9. PRINT COMPLETION MESSAGE
# ------------------------------------------------------------

print("PHASE 10 COMPLETE - FINAL INVESTMENT REPORT AND PROJECT STORYLINE")
print()
print("Output folder created:")
print(output_folder)
print()
print("Files created:")
print("1.", executive_summary_path)
print("2.", final_report_path)
print("3.", github_storyline_path)
print("4.", handover_note_path)
print("5.", file_checklist_path)
print()
print("File checklist:")
print(file_checklist)
print()
print("Final investment conclusion:")
print(
    "Tesco strongly outperformed the FTSE 100, and the additional risk was compensated "
    "by superior long-term performance. However, the outperformance was not low-risk, "
    "as Tesco had higher volatility, deeper drawdowns, and greater stock-specific risk."
)