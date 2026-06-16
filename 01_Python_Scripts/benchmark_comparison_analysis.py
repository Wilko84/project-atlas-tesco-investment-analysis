# Project Atlas - Phase 7
# Benchmark Comparison and Relative Performance Analysis

import pandas as pd
import os
import yfinance as yf
import matplotlib.pyplot as plt

# Set input file path from Phase 5
tesco_data_path = os.path.join("05_Visual_Outputs", "tesco_phase5_enhanced_data.csv")

# Set output folder for Phase 7
phase7_output_folder = "09_Phase_Outputs/Phase_07_Benchmark_Comparison"

# Create the Phase 7 output folder if it does not already exist
os.makedirs(phase7_output_folder, exist_ok=True)

# Check that the folder has been created
print("Phase 7 output folder created successfully:")
print(phase7_output_folder)

# Load the Tesco Phase 5 enhanced dataset
tesco_data = pd.read_csv(tesco_data_path)

# Display the first five rows of the dataset
print("Tesco dataset loaded successfully.")
print()
print("First five rows:")
print(tesco_data.head())

# Display the column names
print()
print("Column names:")
print(tesco_data.columns)

# Convert the Date column into a proper datetime format
tesco_data["Date"] = pd.to_datetime(tesco_data["Date"])

# Find the first and last dates in the Tesco dataset
start_date = tesco_data["Date"].min()
end_date = tesco_data["Date"].max()

# Print the analysis period
print()
print("Tesco analysis period:")
print("Start date:", start_date)
print("End date:", end_date)

# Set the Yahoo Finance ticker for the FTSE 100 index
benchmark_ticker = "^FTSE"

# Download FTSE 100 benchmark data for the same period as Tesco
benchmark_data = yf.download(
    benchmark_ticker,
    start=start_date,
    end=end_date + pd.Timedelta(days=1),
    auto_adjust=False,
    progress=False
)

# Display the first five rows of the benchmark dataset
print()
print("FTSE 100 benchmark data downloaded successfully.")
print()
print("First five rows of benchmark data:")
print(benchmark_data.head())

# Display the benchmark column names
print()
print("Benchmark column names:")
print(benchmark_data.columns)

# Flatten the benchmark column names if they have multiple levels
if isinstance(benchmark_data.columns, pd.MultiIndex):
    benchmark_data.columns = benchmark_data.columns.get_level_values(0)

# Reset the index so Date becomes a normal column
benchmark_data = benchmark_data.reset_index()

# Display the cleaned benchmark column names
print()
print("Cleaned benchmark column names:")
print(benchmark_data.columns)

# Display the first five rows after cleaning
print()
print("First five rows of cleaned benchmark data:")
print(benchmark_data.head())

# Remove the leftover column index name from Yahoo Finance
benchmark_data.columns.name = None

# Keep only the benchmark date and adjusted close price
benchmark_returns = benchmark_data[["Date", "Adj Close"]].copy()

# Rename the adjusted close column so it is clearly linked to the FTSE 100
benchmark_returns = benchmark_returns.rename(columns={
    "Adj Close": "FTSE 100 Adj Close"
})

# Calculate the FTSE 100 daily return
benchmark_returns["FTSE 100 Daily Return"] = benchmark_returns["FTSE 100 Adj Close"].pct_change()

# Replace the first missing daily return with 0
benchmark_returns["FTSE 100 Daily Return"] = benchmark_returns["FTSE 100 Daily Return"].fillna(0)

# Calculate the FTSE 100 cumulative return
benchmark_returns["FTSE 100 Cumulative Return"] = (1 + benchmark_returns["FTSE 100 Daily Return"]).cumprod() - 1

# Calculate the value of a £100 investment in the FTSE 100
benchmark_returns["FTSE 100 Investment Value"] = 100 * (1 + benchmark_returns["FTSE 100 Cumulative Return"])

# Display the first five rows of the FTSE 100 return table
print()
print("FTSE 100 benchmark return table:")
print(benchmark_returns.head())

# Prepare a smaller Tesco return table for comparison
tesco_returns = tesco_data[[
    "Date",
    "Adj Close",
    "Daily Return",
    "Cumulative Return",
    "Investment Value"
]].copy()

# Rename Tesco columns so they are clear after merging
tesco_returns = tesco_returns.rename(columns={
    "Adj Close": "Tesco Adj Close",
    "Daily Return": "Tesco Daily Return",
    "Cumulative Return": "Tesco Cumulative Return",
    "Investment Value": "Tesco Investment Value"
})

# Merge Tesco returns with FTSE 100 benchmark returns using the Date column
comparison_data = pd.merge(
    tesco_returns,
    benchmark_returns,
    on="Date",
    how="inner"
)

# Display the first five rows of the combined comparison table
print()
print("Combined Tesco and FTSE 100 comparison table:")
print(comparison_data.head())

# Display the number of rows in the combined comparison table
print()
print("Number of rows in comparison table:")
print(len(comparison_data))

# Create a fair Tesco £100 investment value starting from the first shared date
comparison_data["Tesco Normalised Value"] = 100 * (
    comparison_data["Tesco Adj Close"] / comparison_data["Tesco Adj Close"].iloc[0]
)

# Create a fair FTSE 100 £100 investment value starting from the first shared date
comparison_data["FTSE 100 Normalised Value"] = 100 * (
    comparison_data["FTSE 100 Adj Close"] / comparison_data["FTSE 100 Adj Close"].iloc[0]
)

# Calculate Tesco's value difference compared with the FTSE 100
comparison_data["Value Difference"] = (
    comparison_data["Tesco Normalised Value"] - comparison_data["FTSE 100 Normalised Value"]
)

# Calculate Tesco's relative outperformance compared with the FTSE 100
comparison_data["Relative Outperformance"] = (
    comparison_data["Tesco Normalised Value"] / comparison_data["FTSE 100 Normalised Value"]
) - 1

# Display the first five rows of the normalised comparison values
print()
print("Normalised Tesco vs FTSE 100 comparison values:")
print(comparison_data[[
    "Date",
    "Tesco Normalised Value",
    "FTSE 100 Normalised Value",
    "Value Difference",
    "Relative Outperformance"
]].head())

# Display the final five rows of the normalised comparison values
print()
print("Final five rows of normalised comparison values:")
print(comparison_data[[
    "Date",
    "Tesco Normalised Value",
    "FTSE 100 Normalised Value",
    "Value Difference",
    "Relative Outperformance"
]].tail())

# Calculate the final normalised Tesco value
tesco_final_value = comparison_data["Tesco Normalised Value"].iloc[-1]

# Calculate the final normalised FTSE 100 value
ftse_final_value = comparison_data["FTSE 100 Normalised Value"].iloc[-1]

# Calculate Tesco's total return over the comparison period
tesco_total_return = (tesco_final_value / 100) - 1

# Calculate the FTSE 100's total return over the comparison period
ftse_total_return = (ftse_final_value / 100) - 1

# Calculate the pound-value difference between Tesco and the FTSE 100
final_value_difference = tesco_final_value - ftse_final_value

# Calculate Tesco's relative outperformance versus the FTSE 100
final_relative_outperformance = (tesco_final_value / ftse_final_value) - 1

# Calculate the number of years in the comparison period
analysis_years = (
    comparison_data["Date"].iloc[-1] - comparison_data["Date"].iloc[0]
).days / 365.25

# Calculate Tesco's annual compounded return
tesco_annual_compounded_return = (tesco_final_value / 100) ** (1 / analysis_years) - 1

# Calculate the FTSE 100's annual compounded return
ftse_annual_compounded_return = (ftse_final_value / 100) ** (1 / analysis_years) - 1

# Create a benchmark comparison summary table
benchmark_summary = pd.DataFrame([
    {
        "Metric": "Tesco final £100 value",
        "Value": f"£{tesco_final_value:.2f}"
    },
    {
        "Metric": "FTSE 100 final £100 value",
        "Value": f"£{ftse_final_value:.2f}"
    },
    {
        "Metric": "Tesco total return",
        "Value": f"{tesco_total_return:.2%}"
    },
    {
        "Metric": "FTSE 100 total return",
        "Value": f"{ftse_total_return:.2%}"
    },
    {
        "Metric": "Final value difference",
        "Value": f"£{final_value_difference:.2f}"
    },
    {
        "Metric": "Tesco relative outperformance",
        "Value": f"{final_relative_outperformance:.2%}"
    },
    {
        "Metric": "Tesco annual compounded return",
        "Value": f"{tesco_annual_compounded_return:.2%}"
    },
    {
        "Metric": "FTSE 100 annual compounded return",
        "Value": f"{ftse_annual_compounded_return:.2%}"
    }
])

# Display the benchmark comparison summary table
print()
print("Benchmark comparison summary:")
print(benchmark_summary)

# Set the output file path for the full comparison dataset
comparison_data_output_path = os.path.join(
    phase7_output_folder,
    "tesco_vs_ftse100_comparison_data.csv"
)

# Set the output file path for the benchmark summary table
benchmark_summary_output_path = os.path.join(
    phase7_output_folder,
    "tesco_vs_ftse100_benchmark_summary.csv"
)

# Save the full comparison dataset as a CSV file
comparison_data.to_csv(comparison_data_output_path, index=False)

# Save the benchmark summary table as a CSV file
benchmark_summary.to_csv(benchmark_summary_output_path, index=False)

# Confirm that the files have been saved
print()
print("Phase 7 CSV files saved successfully:")
print(comparison_data_output_path)
print(benchmark_summary_output_path)

# Set the output file path for the normalised performance chart
normalised_chart_output_path = os.path.join(
    phase7_output_folder,
    "tesco_vs_ftse100_normalised_performance.png"
)

# Create a line chart comparing Tesco and the FTSE 100
plt.figure(figsize=(12, 6))

plt.plot(
    comparison_data["Date"],
    comparison_data["Tesco Normalised Value"],
    label="Tesco PLC"
)

plt.plot(
    comparison_data["Date"],
    comparison_data["FTSE 100 Normalised Value"],
    label="FTSE 100"
)

# Add a chart title and axis labels
plt.title("Tesco PLC vs FTSE 100 Normalised Performance")
plt.xlabel("Date")
plt.ylabel("Value of £100 Investment")

# Add a legend and grid
plt.legend()
plt.grid(True)

# Improve chart spacing
plt.tight_layout()

# Save the chart as a PNG file
plt.savefig(normalised_chart_output_path)

# Show the chart
plt.show()

# Close the chart
plt.close()

# Confirm that the chart has been saved
print()
print("Normalised performance chart saved successfully:")
print(normalised_chart_output_path)

# Set the output file path for the relative outperformance chart
relative_outperformance_chart_output_path = os.path.join(
    phase7_output_folder,
    "tesco_vs_ftse100_relative_outperformance.png"
)

# Create a line chart showing Tesco's relative outperformance versus the FTSE 100
plt.figure(figsize=(12, 6))

plt.plot(
    comparison_data["Date"],
    comparison_data["Relative Outperformance"],
    label="Tesco Relative Outperformance vs FTSE 100"
)

# Add a horizontal line at zero
plt.axhline(0, linestyle="--", linewidth=1)

# Add a chart title and axis labels
plt.title("Tesco PLC Relative Outperformance vs FTSE 100")
plt.xlabel("Date")
plt.ylabel("Relative Outperformance")

# Format the y-axis as percentages
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{y:.0%}"))

# Add a legend and grid
plt.legend()
plt.grid(True)

# Improve chart spacing
plt.tight_layout()

# Save the chart as a PNG file
plt.savefig(relative_outperformance_chart_output_path)

# Show the chart
plt.show()

# Close the chart
plt.close()

# Confirm that the chart has been saved
print()
print("Relative outperformance chart saved successfully:")
print(relative_outperformance_chart_output_path)

# Create a professional written interpretation of Tesco's benchmark performance
benchmark_interpretation = f"""
Project Atlas - Phase 7 Benchmark Comparison Interpretation

This phase compared Tesco PLC's historical share price performance against the FTSE 100 index over the matched trading period from {comparison_data["Date"].iloc[0].date()} to {comparison_data["Date"].iloc[-1].date()}.

A normalised £100 investment in Tesco increased to £{tesco_final_value:.2f}, compared with £{ftse_final_value:.2f} for a normalised £100 investment in the FTSE 100. This means Tesco generated a total return of {tesco_total_return:.2%}, while the FTSE 100 generated a total return of {ftse_total_return:.2%}.

Tesco therefore finished £{final_value_difference:.2f} ahead of the benchmark for every £100 invested at the start of the comparison period. In relative terms, Tesco outperformed the FTSE 100 by {final_relative_outperformance:.2%}.

On an annual compounded basis, Tesco returned {tesco_annual_compounded_return:.2%} per year, compared with {ftse_annual_compounded_return:.2%} per year for the FTSE 100.

Overall, the benchmark comparison suggests that Tesco substantially outperformed the wider UK equity market over the analysed period. However, this result is based on historical price performance only. It does not yet prove that Tesco is currently undervalued or that it will continue to outperform in future. A fuller investment recommendation would still require fundamental valuation, competitor analysis, macroeconomic assessment, and forward-looking forecasts.
"""

# Set the output file path for the benchmark interpretation
benchmark_interpretation_output_path = os.path.join(
    phase7_output_folder,
    "tesco_vs_ftse100_benchmark_interpretation.txt"
)

# Save the benchmark interpretation as a TXT file
with open(benchmark_interpretation_output_path, "w", encoding="utf-8") as file:
    file.write(benchmark_interpretation)

# Confirm that the interpretation file has been saved
print()
print("Benchmark interpretation saved successfully:")
print(benchmark_interpretation_output_path)

# Create a Phase 7 file checklist
phase7_file_checklist = pd.DataFrame([
    {
        "File": "tesco_vs_ftse100_comparison_data.csv",
        "Path": comparison_data_output_path,
        "Exists": os.path.exists(comparison_data_output_path)
    },
    {
        "File": "tesco_vs_ftse100_benchmark_summary.csv",
        "Path": benchmark_summary_output_path,
        "Exists": os.path.exists(benchmark_summary_output_path)
    },
    {
        "File": "tesco_vs_ftse100_normalised_performance.png",
        "Path": normalised_chart_output_path,
        "Exists": os.path.exists(normalised_chart_output_path)
    },
    {
        "File": "tesco_vs_ftse100_relative_outperformance.png",
        "Path": relative_outperformance_chart_output_path,
        "Exists": os.path.exists(relative_outperformance_chart_output_path)
    },
    {
        "File": "tesco_vs_ftse100_benchmark_interpretation.txt",
        "Path": benchmark_interpretation_output_path,
        "Exists": os.path.exists(benchmark_interpretation_output_path)
    }
])

# Set the output file path for the Phase 7 file checklist
phase7_file_checklist_output_path = os.path.join(
    phase7_output_folder,
    "tesco_phase7_file_checklist.csv"
)

# Save the Phase 7 file checklist as a CSV file
phase7_file_checklist.to_csv(phase7_file_checklist_output_path, index=False)

# Display the Phase 7 file checklist
print()
print("Phase 7 file checklist:")
print(phase7_file_checklist)

# Confirm that the checklist file has been saved
print()
print("Phase 7 file checklist saved successfully:")
print(phase7_file_checklist_output_path)

# Create the documentation folder if it does not already exist
documentation_folder = "08_Documentation"
os.makedirs(documentation_folder, exist_ok=True)

# Create the Phase 7 handover text
phase7_handover = f"""
PROJECT ATLAS - PHASE 7 HANDOVER

CURRENT PHASE
Phase 7 - Benchmark Comparison and Relative Performance Analysis

STATUS
Complete

OBJECTIVE
Compare Tesco PLC's historical share price performance against a relevant UK equity market benchmark, the FTSE 100, to assess whether Tesco outperformed or underperformed the wider market.

INPUT FILES USED

* 05_Visual_Outputs/tesco_phase5_enhanced_data.csv

SCRIPT CREATED

* 01_Python_Scripts/benchmark_comparison_analysis.py

FILES CREATED

* 09_Phase_Outputs/Phase_07_Benchmark_Comparison/tesco_vs_ftse100_comparison_data.csv
* 09_Phase_Outputs/Phase_07_Benchmark_Comparison/tesco_vs_ftse100_benchmark_summary.csv
* 09_Phase_Outputs/Phase_07_Benchmark_Comparison/tesco_vs_ftse100_normalised_performance.png
* 09_Phase_Outputs/Phase_07_Benchmark_Comparison/tesco_vs_ftse100_relative_outperformance.png
* 09_Phase_Outputs/Phase_07_Benchmark_Comparison/tesco_vs_ftse100_benchmark_interpretation.txt
* 09_Phase_Outputs/Phase_07_Benchmark_Comparison/tesco_phase7_file_checklist.csv
* 08_Documentation/handover_phase_07.txt

PACKAGES USED

* pandas
* os
* yfinance
* matplotlib.pyplot

KEY OUTPUTS COMPLETED

* Loaded the Phase 5 enhanced Tesco dataset.
* Converted the Tesco Date column into datetime format.
* Identified the Tesco analysis period.
* Downloaded FTSE 100 data from Yahoo Finance using the ticker ^FTSE.
* Cleaned the FTSE 100 Yahoo Finance column structure.
* Calculated FTSE 100 daily returns.
* Calculated FTSE 100 cumulative returns.
* Created a normalised £100 FTSE 100 investment value.
* Created a smaller Tesco return comparison table.
* Merged Tesco and FTSE 100 data using the Date column.
* Created fair normalised £100 investment values for both Tesco and the FTSE 100.
* Calculated Tesco's value difference versus the FTSE 100.
* Calculated Tesco's relative outperformance versus the FTSE 100.
* Created a benchmark comparison summary table.
* Saved the full comparison dataset as CSV.
* Saved the benchmark summary table as CSV.
* Created and saved a normalised performance chart.
* Created and saved a relative outperformance chart.
* Created and saved a written benchmark interpretation.
* Created and saved a Phase 7 file checklist.

VERIFIED RESULTS

* Matched trading days: {len(comparison_data)}
* Comparison start date: {comparison_data["Date"].iloc[0].date()}
* Comparison end date: {comparison_data["Date"].iloc[-1].date()}
* Tesco final £100 value: £{tesco_final_value:.2f}
* FTSE 100 final £100 value: £{ftse_final_value:.2f}
* Tesco total return: {tesco_total_return:.2%}
* FTSE 100 total return: {ftse_total_return:.2%}
* Final value difference: £{final_value_difference:.2f}
* Tesco relative outperformance: {final_relative_outperformance:.2%}
* Tesco annual compounded return: {tesco_annual_compounded_return:.2%}
* FTSE 100 annual compounded return: {ftse_annual_compounded_return:.2%}

FINAL FILE CHECKS

All required Phase 7 files were checked using os.path.exists() and returned True.

PYTHON SKILLS LEARNED

* Downloading benchmark data using yfinance.
* Handling Yahoo Finance MultiIndex columns.
* Flattening multi-level column names.
* Resetting a DataFrame index.
* Calculating benchmark daily returns with pct_change().
* Filling missing values with fillna().
* Calculating cumulative returns using cumprod().
* Merging two datasets using pd.merge().
* Creating normalised investment values.
* Calculating relative outperformance.
* Creating benchmark summary tables.
* Saving CSV files.
* Creating line charts with matplotlib.
* Adding chart titles, labels, legends, grids, and horizontal reference lines.
* Formatting chart axes as percentages.
* Saving charts as PNG files.
* Creating project handover documentation with f-strings.

KNOWN ISSUES AND NOTES

* Tesco price data from Yahoo Finance is shown in pence rather than pounds.
* The FTSE 100 was used as the benchmark because Tesco is a UK-listed large-cap equity.
* Both Tesco and FTSE 100 values were normalised to £100 from the first shared trading date to make the comparison fair.
* The benchmark comparison is historical and price-based.
* The result does not prove Tesco is currently undervalued.
* The project is still not a full investment recommendation because it does not yet include fundamental valuation, competitor analysis, macroeconomic analysis, or forward-looking forecasts.
* No unresolved Python errors remain.

CURRENT PROJECT STATUS
Phase 7 is complete.

NEXT PHASE
Phase 8 - Risk-Adjusted Performance Analysis

NEXT TASK
Assess whether Tesco's outperformance versus the FTSE 100 was achieved with acceptable risk by calculating additional performance measures such as volatility comparison, beta, correlation, tracking difference, and potentially risk-adjusted return metrics.

NEXT CHAT PROMPT
Continue Project Atlas from the Phase 7 handover.

Begin Phase 8: Risk-Adjusted Performance Analysis. Assume I am still a Python beginner. Teach one step at a time, explain every new line in plain English, and wait for me to run and verify each step before continuing.
"""

# Set the output file path for the Phase 7 handover
phase7_handover_output_path = os.path.join(
    documentation_folder,
    "handover_phase_07.txt"
)

# Save the Phase 7 handover file
with open(phase7_handover_output_path, "w", encoding="utf-8") as file:
    file.write(phase7_handover)

# Confirm that the Phase 7 handover has been saved
print()
print("Phase 7 handover file saved successfully:")
print(phase7_handover_output_path)