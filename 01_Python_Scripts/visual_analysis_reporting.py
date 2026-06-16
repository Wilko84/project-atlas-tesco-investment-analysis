import pandas as pd
import matplotlib.pyplot as plt
import os

# Set the file path for the processed Tesco return analysis data
input_file = "03_Processed_Data/tesco_return_analysis.csv"

# Load the processed data into a pandas DataFrame
df = pd.read_csv(input_file)

# Convert the Date column back into datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Set the Date column as the DataFrame index
df = df.set_index("Date")

# Print the first five rows to check the data loaded correctly
print(df.head())

# Print the column names so we can see what data is available
print(df.columns)
# Set the folder path for the Phase 5 visual outputs
output_folder = "05_Visual_Outputs"

# Create the output folder if it does not already exist
os.makedirs(output_folder, exist_ok=True)

# Check that the output folder now exists
print("Output folder exists:", os.path.exists(output_folder))

# Create a clean chart showing the value of a hypothetical £100 Tesco investment
plt.figure(figsize=(10, 6))

# Plot the investment value over time
plt.plot(df.index, df["Investment Value"])

# Add a clear chart title
plt.title("Tesco PLC: Hypothetical £100 Investment Value")

# Add a label to the x-axis
plt.xlabel("Date")

# Add a label to the y-axis
plt.ylabel("Investment Value (£)")

# Add gridlines to make the chart easier to read
plt.grid(True)

# Improve the spacing around the chart
plt.tight_layout()

# Set the file path for saving the chart
investment_chart_file = os.path.join(output_folder, "tesco_clean_investment_value_chart.png")

# Save the chart as a high-quality PNG file
plt.savefig(investment_chart_file, dpi=300)

# Close the chart after saving it
plt.close()

# Check that the chart file was created successfully
print("Investment value chart created:", os.path.exists(investment_chart_file))

# Create a clean chart showing Tesco's drawdowns over time
plt.figure(figsize=(10, 6))

# Plot the drawdown percentage over time
plt.plot(df.index, df["Drawdown"] * 100)

# Add a horizontal line at 0% drawdown
plt.axhline(y=0)

# Add a clear chart title
plt.title("Tesco PLC: Drawdown Over Time")

# Add a label to the x-axis
plt.xlabel("Date")

# Add a label to the y-axis
plt.ylabel("Drawdown (%)")

# Add gridlines to make the chart easier to read
plt.grid(True)

# Improve the spacing around the chart
plt.tight_layout()

# Set the file path for saving the drawdown chart
drawdown_chart_file = os.path.join(output_folder, "tesco_clean_drawdown_chart.png")

# Save the chart as a high-quality PNG file
plt.savefig(drawdown_chart_file, dpi=300)

# Close the chart after saving it
plt.close()

# Check that the drawdown chart file was created successfully
print("Drawdown chart created:", os.path.exists(drawdown_chart_file))

# Create a chart showing the distribution of Tesco's daily returns
plt.figure(figsize=(10, 6))

# Plot a histogram of daily returns
plt.hist(df["Daily Return"] * 100, bins=30)

# Add a vertical line at 0% return
plt.axvline(x=0)

# Add a clear chart title
plt.title("Tesco PLC: Distribution of Daily Returns")

# Add a label to the x-axis
plt.xlabel("Daily Return (%)")

# Add a label to the y-axis
plt.ylabel("Number of Trading Days")

# Add gridlines to make the chart easier to read
plt.grid(True)

# Improve the spacing around the chart
plt.tight_layout()

# Set the file path for saving the daily returns distribution chart
returns_distribution_file = os.path.join(output_folder, "tesco_daily_returns_distribution.png")

# Save the chart as a high-quality PNG file
plt.savefig(returns_distribution_file, dpi=300)

# Close the chart after saving it
plt.close()

# Check that the daily returns distribution chart was created successfully
print("Daily returns distribution chart created:", os.path.exists(returns_distribution_file))

# Calculate Tesco's 30-day rolling annualised volatility
df["Rolling 30-Day Volatility"] = df["Daily Return"].rolling(window=30).std() * (252 ** 0.5) * 100

# Create a chart showing Tesco's rolling volatility over time
plt.figure(figsize=(10, 6))

# Plot the rolling volatility over time
plt.plot(df.index, df["Rolling 30-Day Volatility"])

# Add a clear chart title
plt.title("Tesco PLC: 30-Day Rolling Annualised Volatility")

# Add a label to the x-axis
plt.xlabel("Date")

# Add a label to the y-axis
plt.ylabel("Annualised Volatility (%)")

# Add gridlines to make the chart easier to read
plt.grid(True)

# Improve the spacing around the chart
plt.tight_layout()

# Set the file path for saving the rolling volatility chart
rolling_volatility_file = os.path.join(output_folder, "tesco_rolling_volatility_chart.png")

# Save the chart as a high-quality PNG file
plt.savefig(rolling_volatility_file, dpi=300)

# Close the chart after saving it
plt.close()

# Check that the rolling volatility chart was created successfully
print("Rolling volatility chart created:", os.path.exists(rolling_volatility_file))

# Calculate summary metrics for the Tesco investment analysis
average_daily_return = df["Daily Return"].mean()
daily_volatility = df["Daily Return"].std()
annual_average_return = average_daily_return * 252
annual_volatility = daily_volatility * (252 ** 0.5)
total_return = (df["Investment Value"].iloc[-1] / 100) - 1
annual_compounded_return = (1 + total_return) ** (252 / len(df)) - 1
best_daily_return = df["Daily Return"].max()
worst_daily_return = df["Daily Return"].min()
maximum_drawdown = df["Drawdown"].min()

# Create a summary table using the calculated metrics
summary_df = pd.DataFrame({
    "Metric": [
        "Average Daily Return",
        "Daily Volatility",
        "Annual Average Return",
        "Annual Volatility",
        "Total Return",
        "Annual Compounded Return",
        "Best Daily Return",
        "Worst Daily Return",
        "Maximum Drawdown",
        "Final Investment Value"
    ],
    "Value": [
        f"{average_daily_return:.4%}",
        f"{daily_volatility:.4%}",
        f"{annual_average_return:.2%}",
        f"{annual_volatility:.2%}",
        f"{total_return:.2%}",
        f"{annual_compounded_return:.2%}",
        f"{best_daily_return:.2%}",
        f"{worst_daily_return:.2%}",
        f"{maximum_drawdown:.2%}",
        f"£{df['Investment Value'].iloc[-1]:.2f}"
    ]
})

# Set the file path for saving the summary metrics table
summary_file = os.path.join(output_folder, "tesco_summary_metrics.csv")

# Save the summary metrics table as a CSV file
summary_df.to_csv(summary_file, index=False)

# Print the summary table
print(summary_df)

# Check that the summary metrics file was created successfully
print("Summary metrics file created:", os.path.exists(summary_file))

# Set the file path for saving the enhanced Phase 5 dataset
enhanced_data_file = os.path.join(output_folder, "tesco_phase5_enhanced_data.csv")

# Save the enhanced dataset, including the rolling volatility column
df.to_csv(enhanced_data_file)

# Check that the enhanced dataset file was created successfully
print("Enhanced Phase 5 dataset created:", os.path.exists(enhanced_data_file))
# Set the folder path for the Phase 5 report outputs
report_folder = "07_Reports"

# Create the report folder if it does not already exist
os.makedirs(report_folder, exist_ok=True)

# Check that the report folder now exists
print("Report folder exists:", os.path.exists(report_folder))

# Set the file path for the first draft investment analysis report
report_file = os.path.join(report_folder, "tesco_investment_report_draft.txt")

# Create and write the first draft report
with open(report_file, "w", encoding="utf-8") as file:
    file.write("Tesco PLC Investment Analysis Report\n")
    file.write("====================================\n\n")

    file.write("1. Overview\n")
    file.write("This report analyses Tesco PLC's historical share price performance using adjusted closing price data.\n")
    file.write("The analysis focuses on return, risk, investment value, drawdown, and rolling volatility.\n\n")

    file.write("2. Return Performance\n")
    file.write(f"The hypothetical £100 investment increased to £{df['Investment Value'].iloc[-1]:.2f}.\n")
    file.write(f"The total return over the sample period was {total_return:.2%}.\n")
    file.write(f"The annual compounded return was {annual_compounded_return:.2%}.\n\n")

    file.write("3. Risk Analysis\n")
    file.write(f"The annualised volatility was {annual_volatility:.2%}.\n")
    file.write(f"The maximum drawdown was {maximum_drawdown:.2%}.\n")
    file.write("This means the investment experienced a significant fall from a previous peak during the sample period.\n\n")

    file.write("4. Initial Interpretation\n")
    file.write("Tesco delivered a positive overall return across the sample period, but the investment also experienced meaningful downside risk.\n")
    file.write("The drawdown and rolling volatility charts should be used alongside the return chart to assess whether the return was achieved with acceptable risk.\n\n")

    file.write("5. Next Steps\n")
    file.write("The next stage is to improve the report structure, add chart references, and develop a clearer investment interpretation.\n")

# Check that the report file was created successfully
print("Investment report draft created:", os.path.exists(report_file))

# Set the file path for the Markdown investment analysis report
markdown_report_file = os.path.join(report_folder, "tesco_investment_report_draft.md")

# Create and write the Markdown report
with open(markdown_report_file, "w", encoding="utf-8") as file:
    file.write("# Tesco PLC Investment Analysis Report\n\n")

    file.write("## 1. Overview\n\n")
    file.write("This report analyses Tesco PLC's historical share price performance using adjusted closing price data.\n")
    file.write("The analysis focuses on return performance, risk, drawdowns, rolling volatility, and investment value growth.\n\n")

    file.write("## 2. Key Summary Metrics\n\n")
    file.write(f"- Final investment value: £{df['Investment Value'].iloc[-1]:.2f}\n")
    file.write(f"- Total return: {total_return:.2%}\n")
    file.write(f"- Annual compounded return: {annual_compounded_return:.2%}\n")
    file.write(f"- Annualised volatility: {annual_volatility:.2%}\n")
    file.write(f"- Maximum drawdown: {maximum_drawdown:.2%}\n")
    file.write(f"- Best daily return: {best_daily_return:.2%}\n")
    file.write(f"- Worst daily return: {worst_daily_return:.2%}\n\n")

    file.write("## 3. Chart Outputs Created\n\n")
    file.write("- Investment value chart: tesco_clean_investment_value_chart.png\n")
    file.write("- Drawdown chart: tesco_clean_drawdown_chart.png\n")
    file.write("- Daily returns distribution chart: tesco_daily_returns_distribution.png\n")
    file.write("- Rolling volatility chart: tesco_rolling_volatility_chart.png\n\n")

    file.write("## 4. Initial Interpretation\n\n")
    file.write("Tesco delivered a positive total return across the sample period, with the hypothetical £100 investment more than doubling in value.\n")
    file.write("However, the investment also experienced meaningful downside risk, shown by the maximum drawdown and the variation in rolling volatility.\n")
    file.write("This means the return performance should not be judged in isolation. The risk charts are needed to assess whether the return was achieved with acceptable volatility and drawdown risk.\n\n")

    file.write("## 5. Next Steps\n\n")
    file.write("The next stage is to refine the visual presentation, create a more professional dashboard-style output, and improve the written investment interpretation.\n")

# Check that the Markdown report file was created successfully
print("Markdown report draft created:", os.path.exists(markdown_report_file))

# Create a list of all key Phase 5 output files
phase5_files = [
    investment_chart_file,
    drawdown_chart_file,
    returns_distribution_file,
    rolling_volatility_file,
    summary_file,
    enhanced_data_file,
    report_file,
    markdown_report_file
]

# Print a final Phase 5 file checklist
print("\nPhase 5 output file checklist:")

# Loop through each file and check whether it exists
for file_path in phase5_files:
    print(file_path, "exists:", os.path.exists(file_path))

    # Set the folder path for project documentation
documentation_folder = "08_Documentation"

# Create the documentation folder if it does not already exist
os.makedirs(documentation_folder, exist_ok=True)

# Set the file path for the Phase 5 handover document
handover_file = os.path.join(documentation_folder, "handover_phase_05.txt")

# Create and write the Phase 5 handover document
with open(handover_file, "w", encoding="utf-8") as file:
    file.write("PROJECT ATLAS - PHASE 5 HANDOVER\n\n")

    file.write("CURRENT PHASE\n")
    file.write("Phase 5 - Visual Analysis and Reporting\n\n")

    file.write("STATUS\n")
    file.write("Complete\n\n")

    file.write("OBJECTIVE\n")
    file.write("Use the processed Tesco PLC return-analysis data to create cleaner visual outputs, summary metrics, an enhanced dataset, and early report drafts.\n\n")

    file.write("INPUT FILE USED\n")
    file.write("- 03_Processed_Data/tesco_return_analysis.csv\n\n")

    file.write("SCRIPT CREATED\n")
    file.write("- 01_Python_Scripts/visual_analysis_reporting.py\n\n")

    file.write("FILES CREATED\n")
    file.write("- 05_Visual_Outputs/tesco_clean_investment_value_chart.png\n")
    file.write("- 05_Visual_Outputs/tesco_clean_drawdown_chart.png\n")
    file.write("- 05_Visual_Outputs/tesco_daily_returns_distribution.png\n")
    file.write("- 05_Visual_Outputs/tesco_rolling_volatility_chart.png\n")
    file.write("- 05_Visual_Outputs/tesco_summary_metrics.csv\n")
    file.write("- 05_Visual_Outputs/tesco_phase5_enhanced_data.csv\n")
    file.write("- 07_Reports/tesco_investment_report_draft.txt\n")
    file.write("- 07_Reports/tesco_investment_report_draft.md\n")
    file.write("- 08_Documentation/handover_phase_05.txt\n\n")

    file.write("KEY RESULTS\n")
    file.write(f"- Final investment value: £{df['Investment Value'].iloc[-1]:.2f}\n")
    file.write(f"- Total return: {total_return:.2%}\n")
    file.write(f"- Annual compounded return: {annual_compounded_return:.2%}\n")
    file.write(f"- Annualised volatility: {annual_volatility:.2%}\n")
    file.write(f"- Maximum drawdown: {maximum_drawdown:.2%}\n")
    file.write(f"- Best daily return: {best_daily_return:.2%}\n")
    file.write(f"- Worst daily return: {worst_daily_return:.2%}\n\n")

    file.write("PYTHON SKILLS LEARNED\n")
    file.write("- Creating output folders with os.makedirs().\n")
    file.write("- Saving cleaner charts with matplotlib.\n")
    file.write("- Creating histograms with plt.hist().\n")
    file.write("- Creating rolling volatility calculations with .rolling().std().\n")
    file.write("- Creating summary tables with pd.DataFrame().\n")
    file.write("- Saving summary outputs as CSV files.\n")
    file.write("- Writing automated text and Markdown reports with open() and file.write().\n")
    file.write("- Creating final output file checklists with a for loop.\n\n")

    file.write("CURRENT PROJECT STATUS\n")
    file.write("Phase 5 is complete.\n\n")

    file.write("NEXT PHASE\n")
    file.write("Phase 6 - Investment Interpretation and Dashboard Improvement\n\n")

    file.write("NEXT TASK\n")
    file.write("Improve the written investment interpretation, refine the dashboard/report structure, and start turning the analysis into a more professional portfolio-style project.\n")

# Check that the Phase 5 handover file was created successfully
print("Phase 5 handover file created:", os.path.exists(handover_file))