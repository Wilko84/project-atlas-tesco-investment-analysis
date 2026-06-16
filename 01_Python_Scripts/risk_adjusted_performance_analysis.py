# Phase 8 - Risk-Adjusted Performance Analysis
# Step 1 - Load the Tesco vs FTSE 100 comparison data

import pandas as pd
import os
import matplotlib.pyplot as plt

# Load the Phase 7 comparison dataset
data = pd.read_csv("09_Phase_Outputs/Phase_07_Benchmark_Comparison/tesco_vs_ftse100_comparison_data.csv")

# Show the first 5 rows so we can check the data loaded correctly
print(data.head())

# Show the column names so we know what variables are available
print(data.columns)

# Show the number of rows and columns in the dataset
print(data.shape)

# Step 2 - Select and clean the daily return columns

tesco_return_col = "Tesco Daily Return"
ftse_return_col = "FTSE 100 Daily Return"

# Create a smaller dataset with only the date and the two return columns
returns_data = data[["Date", tesco_return_col, ftse_return_col]].copy()

# Convert Tesco daily returns to numeric values
returns_data[tesco_return_col] = pd.to_numeric(returns_data[tesco_return_col], errors="coerce")

# Convert FTSE 100 daily returns to numeric values
returns_data[ftse_return_col] = pd.to_numeric(returns_data[ftse_return_col], errors="coerce")

# Remove any rows where either return value is missing
returns_data = returns_data.dropna(subset=[tesco_return_col, ftse_return_col])

# Show the first 5 rows of the cleaned return data
print("\nStep 2 - Clean return data preview:")
print(returns_data.head())

# Show the number of rows and columns after cleaning
print("\nStep 2 - Clean return data shape:")
print(returns_data.shape)

# Check whether any missing values remain
print("\nStep 2 - Missing values after cleaning:")
print(returns_data[[tesco_return_col, ftse_return_col]].isna().sum())

# Step 3 - Calculate volatility comparison

trading_days = 252

# Calculate daily volatility for Tesco
tesco_daily_volatility = returns_data[tesco_return_col].std()

# Calculate daily volatility for the FTSE 100
ftse_daily_volatility = returns_data[ftse_return_col].std()

# Convert Tesco daily volatility into annual volatility
tesco_annual_volatility = tesco_daily_volatility * (trading_days ** 0.5)

# Convert FTSE 100 daily volatility into annual volatility
ftse_annual_volatility = ftse_daily_volatility * (trading_days ** 0.5)

# Calculate the difference between Tesco and FTSE 100 annual volatility
volatility_difference = tesco_annual_volatility - ftse_annual_volatility

# Calculate how many times larger Tesco's volatility is compared with the FTSE 100
volatility_ratio = tesco_annual_volatility / ftse_annual_volatility

# Create a summary table for the volatility results
volatility_summary = pd.DataFrame({
    "Metric": [
        "Tesco Daily Volatility",
        "FTSE 100 Daily Volatility",
        "Tesco Annual Volatility",
        "FTSE 100 Annual Volatility",
        "Annual Volatility Difference",
        "Volatility Ratio"
    ],
    "Value": [
        tesco_daily_volatility,
        ftse_daily_volatility,
        tesco_annual_volatility,
        ftse_annual_volatility,
        volatility_difference,
        volatility_ratio
    ]
})

# Show the volatility summary table
print("\nStep 3 - Volatility comparison:")
print(volatility_summary)

# Step 4 - Calculate beta and correlation against the FTSE 100

# Calculate the covariance matrix for Tesco and FTSE 100 daily returns
covariance_matrix = returns_data[[tesco_return_col, ftse_return_col]].cov()

# Extract the covariance between Tesco returns and FTSE 100 returns
tesco_ftse_covariance = covariance_matrix.loc[tesco_return_col, ftse_return_col]

# Calculate the variance of FTSE 100 daily returns
ftse_variance = returns_data[ftse_return_col].var()

# Calculate Tesco's beta against the FTSE 100
tesco_beta = tesco_ftse_covariance / ftse_variance

# Calculate the correlation between Tesco daily returns and FTSE 100 daily returns
tesco_ftse_correlation = returns_data[tesco_return_col].corr(returns_data[ftse_return_col])

# Create a summary table for beta and correlation
beta_correlation_summary = pd.DataFrame({
    "Metric": [
        "Tesco-FTSE Covariance",
        "FTSE 100 Variance",
        "Tesco Beta vs FTSE 100",
        "Tesco-FTSE Correlation"
    ],
    "Value": [
        tesco_ftse_covariance,
        ftse_variance,
        tesco_beta,
        tesco_ftse_correlation
    ]
})

# Show the beta and correlation summary table
print("\nStep 4 - Beta and correlation:")
print(beta_correlation_summary)

# Step 5 - Calculate active return, tracking error, and information ratio

# Calculate Tesco's daily active return compared with the FTSE 100
returns_data["Active Return"] = returns_data[tesco_return_col] - returns_data[ftse_return_col]

# Calculate the average daily active return
average_daily_active_return = returns_data["Active Return"].mean()

# Convert the average daily active return into an annual figure
annual_active_return = average_daily_active_return * trading_days

# Calculate daily tracking error
daily_tracking_error = returns_data["Active Return"].std()

# Convert daily tracking error into annual tracking error
annual_tracking_error = daily_tracking_error * (trading_days ** 0.5)

# Calculate the information ratio
information_ratio = annual_active_return / annual_tracking_error

# Create a summary table for active return and tracking error
tracking_summary = pd.DataFrame({
    "Metric": [
        "Average Daily Active Return",
        "Annual Active Return",
        "Daily Tracking Error",
        "Annual Tracking Error",
        "Information Ratio"
    ],
    "Value": [
        average_daily_active_return,
        annual_active_return,
        daily_tracking_error,
        annual_tracking_error,
        information_ratio
    ]
})

# Show the tracking summary table
print("\nStep 5 - Active return and tracking error:")
print(tracking_summary)

# Step 6 - Calculate return-to-volatility ratios

# Calculate Tesco's total compounded return over the full period
tesco_total_return = (1 + returns_data[tesco_return_col]).prod() - 1

# Calculate FTSE 100's total compounded return over the full period
ftse_total_return = (1 + returns_data[ftse_return_col]).prod() - 1

# Count the number of trading days in the dataset
number_of_days = len(returns_data)

# Convert Tesco's total return into an annual compounded return
tesco_annual_return = (1 + tesco_total_return) ** (trading_days / number_of_days) - 1

# Convert FTSE 100's total return into an annual compounded return
ftse_annual_return = (1 + ftse_total_return) ** (trading_days / number_of_days) - 1

# Calculate Tesco's return-to-volatility ratio
tesco_return_to_volatility = tesco_annual_return / tesco_annual_volatility

# Calculate FTSE 100's return-to-volatility ratio
ftse_return_to_volatility = ftse_annual_return / ftse_annual_volatility

# Create a summary table for risk-adjusted return comparison
risk_adjusted_summary = pd.DataFrame({
    "Metric": [
        "Tesco Total Return",
        "FTSE 100 Total Return",
        "Tesco Annual Compounded Return",
        "FTSE 100 Annual Compounded Return",
        "Tesco Return-to-Volatility Ratio",
        "FTSE 100 Return-to-Volatility Ratio"
    ],
    "Value": [
        tesco_total_return,
        ftse_total_return,
        tesco_annual_return,
        ftse_annual_return,
        tesco_return_to_volatility,
        ftse_return_to_volatility
    ]
})

# Show the risk-adjusted return summary table
print("\nStep 6 - Risk-adjusted return comparison:")
print(risk_adjusted_summary)

# Step 7 - Create final Phase 8 summary table

phase8_summary = pd.DataFrame({
    "Metric": [
        "Tesco Total Return",
        "FTSE 100 Total Return",
        "Tesco Annual Compounded Return",
        "FTSE 100 Annual Compounded Return",
        "Tesco Annual Volatility",
        "FTSE 100 Annual Volatility",
        "Volatility Ratio",
        "Tesco Beta vs FTSE 100",
        "Tesco-FTSE Correlation",
        "Annual Active Return",
        "Annual Tracking Error",
        "Information Ratio",
        "Tesco Return-to-Volatility Ratio",
        "FTSE 100 Return-to-Volatility Ratio"
    ],
    "Value": [
        tesco_total_return,
        ftse_total_return,
        tesco_annual_return,
        ftse_annual_return,
        tesco_annual_volatility,
        ftse_annual_volatility,
        volatility_ratio,
        tesco_beta,
        tesco_ftse_correlation,
        annual_active_return,
        annual_tracking_error,
        information_ratio,
        tesco_return_to_volatility,
        ftse_return_to_volatility
    ]
})

print("\nStep 7 - Final Phase 8 summary table:")
print(phase8_summary)

# Step 8 - Save the Phase 8 summary table

# Create a folder path for the Phase 8 outputs
phase8_output_folder = "09_Phase_Outputs/Phase_08_Risk_Adjusted_Performance_Analysis"

# Create the folder if it does not already exist
os.makedirs(phase8_output_folder, exist_ok=True)

# Create the file path for the Phase 8 summary CSV
phase8_summary_file = os.path.join(phase8_output_folder, "tesco_phase8_risk_adjusted_summary.csv")

# Save the Phase 8 summary table as a CSV file
phase8_summary.to_csv(phase8_summary_file, index=False)

# Confirm that the file has been saved
print("\nStep 8 - Phase 8 summary saved successfully:")
print(phase8_summary_file)

# Step 9 - Create a formatted Phase 8 summary table

# Create a copy of the Phase 8 summary table
phase8_formatted_summary = phase8_summary.copy()

# Rename the original Value column to Raw Value
phase8_formatted_summary = phase8_formatted_summary.rename(columns={"Value": "Raw Value"})

# Create a new column for cleaner presentation values
phase8_formatted_summary["Formatted Value"] = phase8_formatted_summary["Raw Value"].round(4).astype(str)

# List the metrics that should be shown as percentages
percentage_metrics = [
    "Tesco Total Return",
    "FTSE 100 Total Return",
    "Tesco Annual Compounded Return",
    "FTSE 100 Annual Compounded Return",
    "Tesco Annual Volatility",
    "FTSE 100 Annual Volatility",
    "Annual Active Return",
    "Annual Tracking Error"
]

# Convert percentage metrics into percentage format
phase8_formatted_summary.loc[
    phase8_formatted_summary["Metric"].isin(percentage_metrics),
    "Formatted Value"
] = (phase8_formatted_summary["Raw Value"] * 100).round(2).astype(str) + "%"

# Create the file path for the formatted summary CSV
phase8_formatted_summary_file = os.path.join(
    phase8_output_folder,
    "tesco_phase8_formatted_summary.csv"
)

# Save the formatted summary table as a CSV file
phase8_formatted_summary.to_csv(phase8_formatted_summary_file, index=False)

# Show the formatted summary table
print("\nStep 9 - Formatted Phase 8 summary table:")
print(phase8_formatted_summary)

# Confirm that the formatted file has been saved
print("\nStep 9 - Formatted Phase 8 summary saved successfully:")
print(phase8_formatted_summary_file)

# Step 10 - Create Phase 8 written interpretation

phase8_interpretation = f"""
Phase 8 - Risk-Adjusted Performance Analysis

Period analysed: {returns_data["Date"].iloc[0]} to {returns_data["Date"].iloc[-1]}
Number of matched trading days: {number_of_days}

1. Absolute performance
Tesco generated a total return of {tesco_total_return:.2%}, compared with {ftse_total_return:.2%} for the FTSE 100. On an annual compounded basis, Tesco returned {tesco_annual_return:.2%}, compared with {ftse_annual_return:.2%} for the benchmark.

2. Volatility and risk
Tesco's annual volatility was {tesco_annual_volatility:.2%}, compared with {ftse_annual_volatility:.2%} for the FTSE 100. This means Tesco was approximately {volatility_ratio:.2f} times as volatile as the benchmark.

3. Market sensitivity
Tesco's beta against the FTSE 100 was {tesco_beta:.2f}, with a correlation of {tesco_ftse_correlation:.2f}. This suggests Tesco was not strongly driven by broad market movements, despite having higher total volatility.

4. Benchmark-relative performance
Tesco's annual active return was {annual_active_return:.2%}, with annual tracking error of {annual_tracking_error:.2%}. The information ratio was {information_ratio:.2f}, indicating positive benchmark-relative performance, but with meaningful active risk.

5. Overall conclusion
Tesco's outperformance appears acceptable on a basic risk-adjusted basis. Although Tesco was more volatile than the FTSE 100, it delivered a higher annual compounded return and a stronger return-to-volatility ratio. The beta below 1 and moderate correlation suggest that much of Tesco's risk was stock-specific rather than purely market-driven.
"""

# Create the file path for the interpretation text file
phase8_interpretation_file = os.path.join(
    phase8_output_folder,
    "tesco_phase8_risk_adjusted_interpretation.txt"
)

# Save the interpretation as a text file
with open(phase8_interpretation_file, "w", encoding="utf-8") as file:
    file.write(phase8_interpretation)

# Confirm that the interpretation file has been saved
print("\nStep 10 - Phase 8 interpretation saved successfully:")
print(phase8_interpretation_file)

# Show the interpretation in the terminal
print("\nStep 10 - Phase 8 interpretation preview:")
print(phase8_interpretation)
# Step 11 - Create annual return and volatility comparison chart

# Create a small table for charting annual return and annual volatility
risk_return_chart_data = pd.DataFrame({
    "Asset": ["Tesco", "FTSE 100"],
    "Annual Compounded Return": [tesco_annual_return, ftse_annual_return],
    "Annual Volatility": [tesco_annual_volatility, ftse_annual_volatility]
})

# Create a copy of the chart data so we can convert decimals into percentages
risk_return_chart_data_percent = risk_return_chart_data.copy()

# Convert annual compounded return into percentage values
risk_return_chart_data_percent["Annual Compounded Return"] = (
    risk_return_chart_data_percent["Annual Compounded Return"] * 100
)

# Convert annual volatility into percentage values
risk_return_chart_data_percent["Annual Volatility"] = (
    risk_return_chart_data_percent["Annual Volatility"] * 100
)

# Create a bar chart comparing annual return and annual volatility
ax = risk_return_chart_data_percent.plot(
    x="Asset",
    y=["Annual Compounded Return", "Annual Volatility"],
    kind="bar",
    figsize=(9, 6)
)

# Add a clear title to the chart
plt.title("Tesco vs FTSE 100: Annual Return and Volatility")

# Label the vertical axis
plt.ylabel("Percentage (%)")

# Label the horizontal axis
plt.xlabel("Asset")

# Keep the asset names horizontal
plt.xticks(rotation=0)

# Improve spacing so labels do not get cut off
plt.tight_layout()

# Create the file path for the chart
risk_return_chart_file = os.path.join(
    phase8_output_folder,
    "tesco_vs_ftse100_return_volatility_comparison.png"
)

# Save the chart as a high-resolution image
plt.savefig(risk_return_chart_file, dpi=300)

# Close the chart to keep Python tidy
plt.close()

# Confirm that the chart has been saved
print("\nStep 11 - Return and volatility comparison chart saved successfully:")
print(risk_return_chart_file)

# Step 12 - Create Tesco vs FTSE 100 beta scatter chart

# Convert FTSE 100 daily returns into percentage values for the chart
ftse_daily_returns_percent = returns_data[ftse_return_col] * 100

# Convert Tesco daily returns into percentage values for the chart
tesco_daily_returns_percent = returns_data[tesco_return_col] * 100

# Calculate the intercept for the beta line
beta_line_intercept = returns_data[tesco_return_col].mean() - (
    tesco_beta * returns_data[ftse_return_col].mean()
)

# Create x values for the beta line using the lowest and highest FTSE 100 daily returns
beta_line_x = [
    returns_data[ftse_return_col].min(),
    returns_data[ftse_return_col].max()
]

# Create y values for the beta line using the beta equation
beta_line_y = [
    beta_line_intercept + tesco_beta * x_value
    for x_value in beta_line_x
]

# Convert the beta line x values into percentages
beta_line_x_percent = [x_value * 100 for x_value in beta_line_x]

# Convert the beta line y values into percentages
beta_line_y_percent = [y_value * 100 for y_value in beta_line_y]

# Create a new chart area
plt.figure(figsize=(9, 6))

# Create the scatter plot
plt.scatter(ftse_daily_returns_percent, tesco_daily_returns_percent, alpha=0.6)

# Add the beta line
plt.plot(beta_line_x_percent, beta_line_y_percent)

# Add a clear chart title
plt.title("Tesco vs FTSE 100: Daily Return Scatter and Beta Line")

# Label the horizontal axis
plt.xlabel("FTSE 100 Daily Return (%)")

# Label the vertical axis
plt.ylabel("Tesco Daily Return (%)")

# Add gridlines to make the chart easier to read
plt.grid(True)

# Improve spacing so labels do not get cut off
plt.tight_layout()

# Create the file path for the beta scatter chart
beta_scatter_chart_file = os.path.join(
    phase8_output_folder,
    "tesco_vs_ftse100_beta_scatter_chart.png"
)

# Save the beta scatter chart as a high-resolution image
plt.savefig(beta_scatter_chart_file, dpi=300)

# Close the chart to keep Python tidy
plt.close()

# Confirm that the chart has been saved
print("\nStep 12 - Beta scatter chart saved successfully:")
print(beta_scatter_chart_file)

# Step 13 - Create Phase 8 file checklist

# Create a list of the expected Phase 8 output files
phase8_expected_files = [
    phase8_summary_file,
    phase8_formatted_summary_file,
    phase8_interpretation_file,
    risk_return_chart_file,
    beta_scatter_chart_file
]

# Create a checklist table showing whether each file exists
phase8_file_checklist = pd.DataFrame({
    "File Path": phase8_expected_files,
    "File Exists": [os.path.exists(file_path) for file_path in phase8_expected_files]
})

# Create the file path for the checklist CSV
phase8_file_checklist_file = os.path.join(
    phase8_output_folder,
    "tesco_phase8_file_checklist.csv"
)

# Save the checklist as a CSV file
phase8_file_checklist.to_csv(phase8_file_checklist_file, index=False)

# Show the checklist in the terminal
print("\nStep 13 - Phase 8 file checklist:")
print(phase8_file_checklist)

# Confirm that the checklist has been saved
print("\nStep 13 - Phase 8 file checklist saved successfully:")
print(phase8_file_checklist_file)

# Step 14 - Create Phase 8 handover note

# Create the documentation folder path
documentation_folder = "08_Documentation"

# Create the documentation folder if it does not already exist
os.makedirs(documentation_folder, exist_ok=True)

# Create the Phase 8 handover text
phase8_handover = f"""
PROJECT ATLAS - PHASE 8 HANDOVER NOTE

PHASE COMPLETED
Phase 8 - Risk-Adjusted Performance Analysis

PURPOSE
Assess whether Tesco's outperformance versus the FTSE 100 was achieved with acceptable risk.

INPUT FILE USED
09_Phase_Outputs/Phase_07_Benchmark_Comparison/tesco_vs_ftse100_comparison_data.csv

OUTPUT FOLDER CREATED
{phase8_output_folder}

OUTPUT FILES CREATED
1. {phase8_summary_file}
2. {phase8_formatted_summary_file}
3. {phase8_interpretation_file}
4. {risk_return_chart_file}
5. {beta_scatter_chart_file}
6. {phase8_file_checklist_file}

KEY RESULTS
Period analysed: {returns_data["Date"].iloc[0]} to {returns_data["Date"].iloc[-1]}
Matched trading days: {number_of_days}

Tesco total return: {tesco_total_return:.2%}
FTSE 100 total return: {ftse_total_return:.2%}

Tesco annual compounded return: {tesco_annual_return:.2%}
FTSE 100 annual compounded return: {ftse_annual_return:.2%}

Tesco annual volatility: {tesco_annual_volatility:.2%}
FTSE 100 annual volatility: {ftse_annual_volatility:.2%}
Volatility ratio: {volatility_ratio:.2f}

Tesco beta vs FTSE 100: {tesco_beta:.2f}
Tesco-FTSE correlation: {tesco_ftse_correlation:.2f}

Annual active return: {annual_active_return:.2%}
Annual tracking error: {annual_tracking_error:.2%}
Information ratio: {information_ratio:.2f}

Tesco return-to-volatility ratio: {tesco_return_to_volatility:.2f}
FTSE 100 return-to-volatility ratio: {ftse_return_to_volatility:.2f}

INTERPRETATION
Tesco outperformed the FTSE 100 in absolute return terms and also achieved a stronger basic return-to-volatility ratio. However, Tesco was more volatile than the benchmark, with annual volatility of 20.38% compared with 12.66% for the FTSE 100. Tesco's beta of 0.57 and correlation of 0.35 suggest that its risk was not mainly explained by broad FTSE 100 market movements. The information ratio of 0.42 indicates positive benchmark-relative performance, but with meaningful active risk.

STATUS
Phase 8 is complete.

NEXT RECOMMENDED PHASE
Phase 9 - Drawdown and Downside Risk Analysis

POSSIBLE PHASE 9 TASKS
- Calculate Tesco and FTSE 100 drawdowns
- Compare maximum drawdown
- Create drawdown charts
- Calculate downside volatility
- Calculate Sortino-style risk-adjusted performance
- Create written downside-risk interpretation

IMPORTANT FOLDER STRUCTURE NOTE
Do not rename existing folders yet. Folder cleanup should be left until the final project structure and GitHub refactor phase.
"""

# Create the file path for the Phase 8 handover note
phase8_handover_file = os.path.join(
    documentation_folder,
    "handover_phase_08.txt"
)

# Save the Phase 8 handover note
with open(phase8_handover_file, "w", encoding="utf-8") as file:
    file.write(phase8_handover)

# Confirm that the handover note has been saved
print("\nStep 14 - Phase 8 handover note saved successfully:")
print(phase8_handover_file)

# Show the handover note in the terminal
print("\nStep 14 - Phase 8 handover preview:")
print(phase8_handover)