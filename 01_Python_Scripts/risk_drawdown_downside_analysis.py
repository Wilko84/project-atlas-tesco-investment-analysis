# ============================================================
# PROJECT ATLAS
# Phase 9 - Drawdown and Downside Risk Analysis
# Purpose: Assess Tesco and FTSE 100 downside risk, drawdowns,
# and Sortino-style risk-adjusted performance.
# ============================================================


# ------------------------------------------------------------
# 1. Import required libraries
# ------------------------------------------------------------

import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

# ------------------------------------------------------------
# 2. Set project file paths
# ------------------------------------------------------------

input_file = Path("09_Phase_Outputs/Phase_07_Benchmark_Comparison/tesco_vs_ftse100_comparison_data.csv")

output_folder = Path("09_Phase_Outputs/Phase_09_Drawdown_and_Downside_Risk_Analysis")
output_folder.mkdir(exist_ok=True)


# ------------------------------------------------------------
# 3. Load the Phase 7 comparison dataset
# ------------------------------------------------------------

df = pd.read_csv(input_file)


# ------------------------------------------------------------
# 4. Inspect the dataset
# ------------------------------------------------------------

print("Phase 9 - Drawdown and Downside Risk Analysis")
print("=" * 60)

print("\nDataset loaded successfully.")
print(f"Rows: {len(df)}")
print(f"Columns: {len(df.columns)}")

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst five rows:")
print(df.head())

# ------------------------------------------------------------
# 5. Prepare date column and sort data
# ------------------------------------------------------------

df["Date"] = pd.to_datetime(df["Date"])

df = df.sort_values("Date").reset_index(drop=True)


# ------------------------------------------------------------
# 6. Calculate running peaks
# ------------------------------------------------------------

df["Tesco Running Peak"] = df["Tesco Investment Value"].cummax()

df["FTSE 100 Running Peak"] = df["FTSE 100 Investment Value"].cummax()


# ------------------------------------------------------------
# 7. Calculate drawdowns
# ------------------------------------------------------------

df["Tesco Drawdown"] = (df["Tesco Investment Value"] / df["Tesco Running Peak"]) - 1

df["FTSE 100 Drawdown"] = (df["FTSE 100 Investment Value"] / df["FTSE 100 Running Peak"]) - 1


# ------------------------------------------------------------
# 8. Identify maximum drawdowns
# ------------------------------------------------------------

tesco_max_drawdown = df["Tesco Drawdown"].min()
ftse_max_drawdown = df["FTSE 100 Drawdown"].min()

tesco_max_drawdown_date = df.loc[df["Tesco Drawdown"].idxmin(), "Date"]
ftse_max_drawdown_date = df.loc[df["FTSE 100 Drawdown"].idxmin(), "Date"]


# ------------------------------------------------------------
# 9. Print drawdown results
# ------------------------------------------------------------

print("\nDrawdown calculations completed.")
print("=" * 60)

print(f"Tesco maximum drawdown: {tesco_max_drawdown:.2%}")
print(f"Tesco maximum drawdown date: {tesco_max_drawdown_date.date()}")

print(f"\nFTSE 100 maximum drawdown: {ftse_max_drawdown:.2%}")
print(f"FTSE 100 maximum drawdown date: {ftse_max_drawdown_date.date()}")

print("\nDrawdown preview:")
print(
    df[
        [
            "Date",
            "Tesco Investment Value",
            "Tesco Running Peak",
            "Tesco Drawdown",
            "FTSE 100 Investment Value",
            "FTSE 100 Running Peak",
            "FTSE 100 Drawdown",
        ]
    ].head()
)
# ------------------------------------------------------------
# 10. Create drawdown comparison chart
# ------------------------------------------------------------

drawdown_chart_file = output_folder / "tesco_vs_ftse100_drawdown_comparison.png"

plt.figure(figsize=(12, 6))

plt.plot(df["Date"], df["Tesco Drawdown"], label="Tesco Drawdown")
plt.plot(df["Date"], df["FTSE 100 Drawdown"], label="FTSE 100 Drawdown")

plt.axhline(0, linewidth=1)

plt.title("Tesco vs FTSE 100 Drawdown Comparison")
plt.xlabel("Date")
plt.ylabel("Drawdown")
plt.gca().yaxis.set_major_formatter(PercentFormatter(1.0))

plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(drawdown_chart_file, dpi=300, bbox_inches="tight")
plt.close()


# ------------------------------------------------------------
# 11. Confirm chart output
# ------------------------------------------------------------

print("\nDrawdown chart created.")
print(f"Saved to: {drawdown_chart_file}")
print(f"File exists: {drawdown_chart_file.exists()}")

# ------------------------------------------------------------
# 12. Calculate downside volatility
# ------------------------------------------------------------

trading_days_per_year = 252
target_daily_return = 0

tesco_downside_returns = np.minimum(df["Tesco Daily Return"] - target_daily_return, 0)
ftse_downside_returns = np.minimum(df["FTSE 100 Daily Return"] - target_daily_return, 0)

tesco_daily_downside_volatility = np.sqrt(np.mean(tesco_downside_returns ** 2))
ftse_daily_downside_volatility = np.sqrt(np.mean(ftse_downside_returns ** 2))

tesco_annual_downside_volatility = tesco_daily_downside_volatility * np.sqrt(trading_days_per_year)
ftse_annual_downside_volatility = ftse_daily_downside_volatility * np.sqrt(trading_days_per_year)


# ------------------------------------------------------------
# 13. Calculate annual compounded returns
# ------------------------------------------------------------

number_of_trading_days = len(df)
number_of_years = number_of_trading_days / trading_days_per_year

tesco_total_return = (df["Tesco Investment Value"].iloc[-1] / 100) - 1
ftse_total_return = (df["FTSE 100 Investment Value"].iloc[-1] / 100) - 1

tesco_annual_compounded_return = (1 + tesco_total_return) ** (1 / number_of_years) - 1
ftse_annual_compounded_return = (1 + ftse_total_return) ** (1 / number_of_years) - 1


# ------------------------------------------------------------
# 14. Calculate Sortino-style ratios
# ------------------------------------------------------------

tesco_sortino_style_ratio = tesco_annual_compounded_return / tesco_annual_downside_volatility
ftse_sortino_style_ratio = ftse_annual_compounded_return / ftse_annual_downside_volatility


# ------------------------------------------------------------
# 15. Print downside risk results
# ------------------------------------------------------------

print("\nDownside risk calculations completed.")
print("=" * 60)

print(f"Tesco annual downside volatility: {tesco_annual_downside_volatility:.2%}")
print(f"FTSE 100 annual downside volatility: {ftse_annual_downside_volatility:.2%}")

print(f"\nTesco annual compounded return: {tesco_annual_compounded_return:.2%}")
print(f"FTSE 100 annual compounded return: {ftse_annual_compounded_return:.2%}")

print(f"\nTesco Sortino-style ratio: {tesco_sortino_style_ratio:.2f}")
print(f"FTSE 100 Sortino-style ratio: {ftse_sortino_style_ratio:.2f}")

# ------------------------------------------------------------
# 16. Create Phase 9 raw summary table
# ------------------------------------------------------------

period_start = df["Date"].min()
period_end = df["Date"].max()

phase9_summary = pd.DataFrame(
    {
        "Metric": [
            "Period Start",
            "Period End",
            "Matched Trading Days",
            "Total Return",
            "Annual Compounded Return",
            "Maximum Drawdown",
            "Maximum Drawdown Date",
            "Annual Downside Volatility",
            "Sortino-Style Ratio",
        ],
        "Tesco": [
            period_start,
            period_end,
            number_of_trading_days,
            tesco_total_return,
            tesco_annual_compounded_return,
            tesco_max_drawdown,
            tesco_max_drawdown_date,
            tesco_annual_downside_volatility,
            tesco_sortino_style_ratio,
        ],
        "FTSE 100": [
            period_start,
            period_end,
            number_of_trading_days,
            ftse_total_return,
            ftse_annual_compounded_return,
            ftse_max_drawdown,
            ftse_max_drawdown_date,
            ftse_annual_downside_volatility,
            ftse_sortino_style_ratio,
        ],
    }
)


# ------------------------------------------------------------
# 17. Create Phase 9 formatted summary table
# ------------------------------------------------------------

phase9_formatted_summary = pd.DataFrame(
    {
        "Metric": [
            "Period Analysed",
            "Matched Trading Days",
            "Total Return",
            "Annual Compounded Return",
            "Maximum Drawdown",
            "Maximum Drawdown Date",
            "Annual Downside Volatility",
            "Sortino-Style Ratio",
        ],
        "Tesco": [
            f"{period_start.date()} to {period_end.date()}",
            f"{number_of_trading_days:,}",
            f"{tesco_total_return:.2%}",
            f"{tesco_annual_compounded_return:.2%}",
            f"{tesco_max_drawdown:.2%}",
            tesco_max_drawdown_date.date(),
            f"{tesco_annual_downside_volatility:.2%}",
            f"{tesco_sortino_style_ratio:.2f}",
        ],
        "FTSE 100": [
            f"{period_start.date()} to {period_end.date()}",
            f"{number_of_trading_days:,}",
            f"{ftse_total_return:.2%}",
            f"{ftse_annual_compounded_return:.2%}",
            f"{ftse_max_drawdown:.2%}",
            ftse_max_drawdown_date.date(),
            f"{ftse_annual_downside_volatility:.2%}",
            f"{ftse_sortino_style_ratio:.2f}",
        ],
    }
)


# ------------------------------------------------------------
# 18. Save Phase 9 summary tables
# ------------------------------------------------------------

raw_summary_file = output_folder / "tesco_phase9_downside_risk_summary.csv"
formatted_summary_file = output_folder / "tesco_phase9_formatted_summary.csv"

phase9_summary.to_csv(raw_summary_file, index=False)
phase9_formatted_summary.to_csv(formatted_summary_file, index=False)


# ------------------------------------------------------------
# 19. Print saved summary confirmation
# ------------------------------------------------------------

print("\nPhase 9 summary tables created.")
print("=" * 60)

print("\nFormatted Phase 9 summary:")
print(phase9_formatted_summary)

print(f"\nRaw summary saved to: {raw_summary_file}")
print(f"File exists: {raw_summary_file.exists()}")

print(f"\nFormatted summary saved to: {formatted_summary_file}")
print(f"File exists: {formatted_summary_file.exists()}")

# ------------------------------------------------------------
# 20. Save full Phase 9 drawdown dataset
# ------------------------------------------------------------

drawdown_data_file = output_folder / "tesco_phase9_drawdown_data.csv"

drawdown_columns = [
    "Date",
    "Tesco Investment Value",
    "Tesco Running Peak",
    "Tesco Drawdown",
    "FTSE 100 Investment Value",
    "FTSE 100 Running Peak",
    "FTSE 100 Drawdown",
    "Tesco Daily Return",
    "FTSE 100 Daily Return",
]

df[drawdown_columns].to_csv(drawdown_data_file, index=False)


# ------------------------------------------------------------
# 21. Calculate comparison metrics for interpretation
# ------------------------------------------------------------

max_drawdown_difference = abs(tesco_max_drawdown) - abs(ftse_max_drawdown)
downside_volatility_ratio = tesco_annual_downside_volatility / ftse_annual_downside_volatility
sortino_difference = tesco_sortino_style_ratio - ftse_sortino_style_ratio


# ------------------------------------------------------------
# 22. Create written downside-risk interpretation
# ------------------------------------------------------------

interpretation = f"""
PROJECT ATLAS - PHASE 9 DRAWDOWN AND DOWNSIDE RISK INTERPRETATION

Period analysed:
{period_start.date()} to {period_end.date()}

Matched trading days:
{number_of_trading_days:,}

Purpose:
This phase assesses whether Tesco's outperformance versus the FTSE 100 was achieved with acceptable downside risk. The analysis focuses on maximum drawdown, annual downside volatility, and a Sortino-style risk-adjusted performance measure.

Key findings:

1. Total return and annual compounded return
Tesco generated a total return of {tesco_total_return:.2%}, compared with {ftse_total_return:.2%} for the FTSE 100. On an annual compounded basis, Tesco returned {tesco_annual_compounded_return:.2%}, compared with {ftse_annual_compounded_return:.2%} for the benchmark. This confirms that Tesco substantially outperformed the FTSE 100 over the full analysis period.

2. Maximum drawdown
Tesco's maximum drawdown was {tesco_max_drawdown:.2%}, occurring on {tesco_max_drawdown_date.date()}. The FTSE 100's maximum drawdown was {ftse_max_drawdown:.2%}, occurring on {ftse_max_drawdown_date.date()}. Tesco therefore experienced a deeper peak-to-trough fall than the benchmark, with its maximum drawdown being {max_drawdown_difference:.2%} worse in absolute terms.

3. Downside volatility
Tesco's annual downside volatility was {tesco_annual_downside_volatility:.2%}, compared with {ftse_annual_downside_volatility:.2%} for the FTSE 100. This means Tesco had higher negative-return risk than the benchmark. Tesco's downside volatility was approximately {downside_volatility_ratio:.2f} times the FTSE 100's downside volatility.

4. Sortino-style risk-adjusted performance
Tesco's Sortino-style ratio was {tesco_sortino_style_ratio:.2f}, compared with {ftse_sortino_style_ratio:.2f} for the FTSE 100. This suggests that, despite higher downside volatility and a deeper maximum drawdown, Tesco generated stronger return per unit of downside risk than the benchmark.

Overall interpretation:
Tesco's outperformance was not achieved without risk. The stock suffered a substantially deeper maximum drawdown than the FTSE 100 and also had higher annual downside volatility. However, Tesco's stronger annual compounded return meant that it still achieved a higher Sortino-style ratio than the benchmark. Therefore, Tesco's downside risk was meaningful, but the additional downside exposure was compensated by superior long-term performance over the period analysed.

Investment conclusion:
From a downside-risk perspective, Tesco appears to have been a higher-risk but higher-reward investment relative to the FTSE 100. The main weakness is the deeper maximum drawdown, which would have been important for risk-averse investors. However, the stronger Sortino-style ratio indicates that Tesco's return performance was strong enough to justify the additional downside risk over the sample period.
"""


# ------------------------------------------------------------
# 23. Save written interpretation
# ------------------------------------------------------------

interpretation_file = output_folder / "tesco_phase9_downside_risk_interpretation.txt"

with open(interpretation_file, "w", encoding="utf-8") as file:
    file.write(interpretation.strip())


# ------------------------------------------------------------
# 24. Confirm Phase 9 interpretation outputs
# ------------------------------------------------------------

print("\nPhase 9 drawdown data and interpretation created.")
print("=" * 60)

print(f"Drawdown data saved to: {drawdown_data_file}")
print(f"File exists: {drawdown_data_file.exists()}")

print(f"\nInterpretation saved to: {interpretation_file}")
print(f"File exists: {interpretation_file.exists()}")

print("\nInterpretation preview:")
print(interpretation.strip()[:1000])

# ------------------------------------------------------------
# 25. Create Phase 9 file checklist
# ------------------------------------------------------------

phase9_expected_files = [
    drawdown_chart_file,
    raw_summary_file,
    formatted_summary_file,
    drawdown_data_file,
    interpretation_file,
]

phase9_file_checklist = pd.DataFrame(
    {
        "File": [file.name for file in phase9_expected_files],
        "Folder": [str(file.parent) for file in phase9_expected_files],
        "Exists": [file.exists() for file in phase9_expected_files],
    }
)


# ------------------------------------------------------------
# 26. Save Phase 9 file checklist
# ------------------------------------------------------------

file_checklist_file = output_folder / "tesco_phase9_file_checklist.csv"

phase9_file_checklist.to_csv(file_checklist_file, index=False)


# ------------------------------------------------------------
# 27. Confirm Phase 9 file checklist
# ------------------------------------------------------------

print("\nPhase 9 file checklist created.")
print("=" * 60)

print(phase9_file_checklist)

print(f"\nFile checklist saved to: {file_checklist_file}")
print(f"File exists: {file_checklist_file.exists()}")

all_phase9_files_created = phase9_file_checklist["Exists"].all() and file_checklist_file.exists()

print(f"\nAll Phase 9 files created successfully: {all_phase9_files_created}")

# ------------------------------------------------------------
# 28. Create Phase 9 handover note
# ------------------------------------------------------------

handover_file = Path("08_Documentation/handover_phase_09.txt")

handover_text = """
PROJECT ATLAS - PHASE 9 HANDOVER NOTE

PHASE COMPLETED
Phase 9 - Drawdown and Downside Risk Analysis

PURPOSE
Assess whether Tesco's outperformance versus the FTSE 100 was achieved with acceptable downside risk.

SCRIPT USED
01_Python_Scripts/risk_drawdown_downside_analysis.py

INPUT FILE USED
09_Phase_Outputs/Phase_07_Benchmark_Comparison/tesco_vs_ftse100_comparison_data.csv

OUTPUT FOLDER CREATED
09_Phase_Outputs/Phase_09_Drawdown_and_Downside_Risk_Analysis

OUTPUT FILES CREATED
1. 09_Phase_Outputs/Phase_09_Drawdown_and_Downside_Risk_Analysis/tesco_vs_ftse100_drawdown_comparison.png
2. 09_Phase_Outputs/Phase_09_Drawdown_and_Downside_Risk_Analysis/tesco_phase9_downside_risk_summary.csv
3. 09_Phase_Outputs/Phase_09_Drawdown_and_Downside_Risk_Analysis/tesco_phase9_formatted_summary.csv
4. 09_Phase_Outputs/Phase_09_Drawdown_and_Downside_Risk_Analysis/tesco_phase9_drawdown_data.csv
5. 09_Phase_Outputs/Phase_09_Drawdown_and_Downside_Risk_Analysis/tesco_phase9_downside_risk_interpretation.txt
6. 09_Phase_Outputs/Phase_09_Drawdown_and_Downside_Risk_Analysis/tesco_phase9_file_checklist.csv

KEY RESULTS
Period analysed: 2021-06-14 to 2026-06-11
Matched trading days: 1,261

Tesco total return: 105.37%
FTSE 100 total return: 44.18%

Tesco annual compounded return: 15.47%
FTSE 100 annual compounded return: 7.59%

Tesco maximum drawdown: -34.34%
Tesco maximum drawdown date: 2022-10-12

FTSE 100 maximum drawdown: -13.43%
FTSE 100 maximum drawdown date: 2025-04-09

Tesco annual downside volatility: 14.55%
FTSE 100 annual downside volatility: 9.22%

Tesco Sortino-style ratio: 1.06
FTSE 100 Sortino-style ratio: 0.82

INTERPRETATION
Tesco had meaningfully higher downside risk and a much deeper maximum drawdown than the FTSE 100. However, Tesco's stronger compounded return produced a higher Sortino-style ratio, meaning the additional downside risk was compensated by stronger long-term performance over the sample period.

STATUS
Phase 9 is complete.

NEXT RECOMMENDED PHASE
Phase 10 - Final Investment Report and Project Storyline

IMPORTANT FOLDER STRUCTURE NOTE
Do not rename existing folders yet. Folder cleanup should be left until the final project structure and GitHub refactor phase.
"""

with open(handover_file, "w", encoding="utf-8") as file:
    file.write(handover_text.strip())

print("\nPhase 9 handover note created.")
print(f"Saved to: {handover_file}")
print(f"File exists: {handover_file.exists()}")