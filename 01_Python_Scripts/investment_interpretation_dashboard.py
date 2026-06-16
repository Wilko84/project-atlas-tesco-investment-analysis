# PROJECT ATLAS - PHASE 6
# Investment Interpretation and Dashboard Improvement

import pandas as pd
import os


# --------------------------------------------------
# 1. Define input file paths
# --------------------------------------------------

enhanced_data_file = "05_Visual_Outputs/tesco_phase5_enhanced_data.csv"
summary_metrics_file = "05_Visual_Outputs/tesco_summary_metrics.csv"


# --------------------------------------------------
# 2. Define Phase 6 output folder
# --------------------------------------------------

phase6_output_folder = "09_Phase_Outputs/Phase_06_Investment_Interpretation"


# --------------------------------------------------
# 3. Create the Phase 6 output folder if it does not exist
# --------------------------------------------------

os.makedirs(phase6_output_folder, exist_ok=True)


# --------------------------------------------------
# 4. Load the Phase 5 enhanced dataset
# --------------------------------------------------

tesco_data = pd.read_csv(enhanced_data_file)


# --------------------------------------------------
# 5. Load the Phase 5 summary metrics
# --------------------------------------------------

summary_metrics = pd.read_csv(summary_metrics_file)


# --------------------------------------------------
# 6. Print basic checks
# --------------------------------------------------

print("Phase 6 setup complete.")
print("-----------------------")

print("Enhanced Tesco dataset loaded:")
print(tesco_data.head())

print("\nSummary metrics loaded:")
print(summary_metrics)

print("\nPhase 6 output folder exists:")
print(os.path.exists(phase6_output_folder))

# --------------------------------------------------
# 7. Convert summary metrics into a dictionary
# --------------------------------------------------

metrics_dict = dict(zip(summary_metrics["Metric"], summary_metrics["Value"]))


# --------------------------------------------------
# 8. Store key metrics in separate variables
# --------------------------------------------------

average_daily_return = metrics_dict["Average Daily Return"]
daily_volatility = metrics_dict["Daily Volatility"]
annual_average_return = metrics_dict["Annual Average Return"]
annual_volatility = metrics_dict["Annual Volatility"]
total_return = metrics_dict["Total Return"]
annual_compounded_return = metrics_dict["Annual Compounded Return"]
best_daily_return = metrics_dict["Best Daily Return"]
worst_daily_return = metrics_dict["Worst Daily Return"]
maximum_drawdown = metrics_dict["Maximum Drawdown"]
final_investment_value = metrics_dict["Final Investment Value"]


# --------------------------------------------------
# 9. Create professional interpretation statements
# --------------------------------------------------

interpretation_statements = [
    {
        "Area": "Return Performance",
        "Metric": "Total Return",
        "Interpretation": f"Tesco generated a total return of {total_return} over the analysis period. This means a hypothetical £100 investment would have increased to {final_investment_value}, showing strong cumulative growth."
    },
    {
        "Area": "Annualised Performance",
        "Metric": "Annual Compounded Return",
        "Interpretation": f"The annual compounded return was {annual_compounded_return}. This shows the approximate yearly growth rate after allowing for compounding, making it more useful than a simple average when judging long-term investment performance."
    },
    {
        "Area": "Risk",
        "Metric": "Annual Volatility",
        "Interpretation": f"Tesco had annualised volatility of {annual_volatility}. This indicates that the share price experienced meaningful fluctuations, so the return was not achieved without risk."
    },
    {
        "Area": "Downside Risk",
        "Metric": "Maximum Drawdown",
        "Interpretation": f"The maximum drawdown was {maximum_drawdown}. This shows the largest fall from a previous peak during the period and highlights the potential downside an investor would have needed to tolerate."
    },
    {
        "Area": "Short-Term Movement",
        "Metric": "Best and Worst Daily Return",
        "Interpretation": f"The best daily return was {best_daily_return}, while the worst daily return was {worst_daily_return}. This shows that Tesco experienced both positive and negative short-term price shocks during the investment period."
    }
]


# --------------------------------------------------
# 10. Convert the interpretation statements into a DataFrame
# --------------------------------------------------

interpretation_df = pd.DataFrame(interpretation_statements)


# --------------------------------------------------
# 11. Save the interpretation table as a CSV file
# --------------------------------------------------

interpretation_csv_file = os.path.join(
    phase6_output_folder,
    "tesco_investment_interpretation_statements.csv"
)

interpretation_df.to_csv(interpretation_csv_file, index=False)


# --------------------------------------------------
# 12. Save the interpretation statements as a TXT report
# --------------------------------------------------

interpretation_txt_file = os.path.join(
    phase6_output_folder,
    "tesco_investment_interpretation_summary.txt"
)

with open(interpretation_txt_file, "w", encoding="utf-8") as file:
    file.write("Tesco PLC Investment Interpretation Summary\n")
    file.write("==========================================\n\n")

    for statement in interpretation_statements:
        file.write(statement["Area"] + "\n")
        file.write("-" * len(statement["Area"]) + "\n")
        file.write(statement["Interpretation"] + "\n\n")


# --------------------------------------------------
# 13. Print Phase 6 Step 2 checks
# --------------------------------------------------

print("\nPhase 6 Step 2 complete.")
print("------------------------")

print("\nInvestment interpretation statements:")
print(interpretation_df)

print("\nInterpretation CSV file created:")
print(os.path.exists(interpretation_csv_file))

print("\nInterpretation TXT file created:")
print(os.path.exists(interpretation_txt_file))

# --------------------------------------------------
# 14. Create a professional dashboard summary table
# --------------------------------------------------

dashboard_summary = [
    {
        "Dashboard Area": "Growth",
        "Key Metric": "Total Return",
        "Value": total_return,
        "Investor Meaning": "Shows the total percentage gain from holding Tesco over the full analysis period.",
        "Dashboard Comment": "Tesco delivered strong cumulative growth over the period analysed."
    },
    {
        "Dashboard Area": "Annualised Return",
        "Key Metric": "Annual Compounded Return",
        "Value": annual_compounded_return,
        "Investor Meaning": "Shows the approximate yearly return after allowing for compounding.",
        "Dashboard Comment": "The compounded return suggests Tesco produced a solid long-term return profile."
    },
    {
        "Dashboard Area": "Volatility Risk",
        "Key Metric": "Annual Volatility",
        "Value": annual_volatility,
        "Investor Meaning": "Shows how much Tesco's returns fluctuated on an annualised basis.",
        "Dashboard Comment": "The investment involved noticeable risk, with returns varying meaningfully over time."
    },
    {
        "Dashboard Area": "Downside Risk",
        "Key Metric": "Maximum Drawdown",
        "Value": maximum_drawdown,
        "Investor Meaning": "Shows the largest fall from a previous investment peak.",
        "Dashboard Comment": "The maximum drawdown highlights that investors needed to tolerate a significant temporary loss."
    },
    {
        "Dashboard Area": "Short-Term Shock",
        "Key Metric": "Worst Daily Return",
        "Value": worst_daily_return,
        "Investor Meaning": "Shows the largest one-day percentage loss in the dataset.",
        "Dashboard Comment": "The worst daily return shows that Tesco experienced sharp short-term negative price movement."
    },
    {
        "Dashboard Area": "Investment Outcome",
        "Key Metric": "Final £100 Investment Value",
        "Value": final_investment_value,
        "Investor Meaning": "Shows what a hypothetical £100 investment grew to by the end of the period.",
        "Dashboard Comment": "The final investment value gives a clear practical summary of Tesco's overall performance."
    }
]


# --------------------------------------------------
# 15. Convert the dashboard summary into a DataFrame
# --------------------------------------------------

dashboard_summary_df = pd.DataFrame(dashboard_summary)


# --------------------------------------------------
# 16. Save the dashboard summary table as a CSV file
# --------------------------------------------------

dashboard_summary_file = os.path.join(
    phase6_output_folder,
    "tesco_dashboard_summary_table.csv"
)

dashboard_summary_df.to_csv(dashboard_summary_file, index=False)


# --------------------------------------------------
# 17. Print Phase 6 Step 3 checks
# --------------------------------------------------

print("\nPhase 6 Step 3 complete.")
print("------------------------")

print("\nDashboard summary table:")
print(dashboard_summary_df)

print("\nDashboard summary CSV file created:")
print(os.path.exists(dashboard_summary_file))

# --------------------------------------------------
# 18. Create a professional written investment conclusion
# --------------------------------------------------

investment_conclusion = f"""
Tesco PLC Investment Conclusion
===============================

Overall Performance
-------------------
Over the analysis period, Tesco produced a total return of {total_return}. A hypothetical £100 investment increased to {final_investment_value}, indicating that the share delivered strong cumulative growth during the period analysed.

Annualised Return
-----------------
The annual compounded return was {annual_compounded_return}. This is a useful measure because it shows the approximate yearly growth rate after allowing for compounding. Compared with the arithmetic annual average return of {annual_average_return}, the compounded return gives a more realistic view of the investor's long-term experience.

Risk and Volatility
-------------------
Tesco's annualised volatility was {annual_volatility}. This shows that the investment experienced meaningful price fluctuations. Although the return performance was positive overall, the level of volatility suggests that investors were exposed to noticeable market risk.

Downside Risk
-------------
The maximum drawdown was {maximum_drawdown}. This means the investment experienced a significant fall from a previous peak at some point during the analysis period. This is important because an investor would have needed to tolerate a temporary loss before benefiting from the final positive return.

Short-Term Price Movement
-------------------------
The best daily return was {best_daily_return}, while the worst daily return was {worst_daily_return}. This shows that Tesco experienced both positive and negative short-term price shocks, which is normal for equity investments but still important when assessing risk.

Professional Judgement
----------------------
Overall, the analysis suggests that Tesco delivered a strong positive investment outcome over the period studied. The final investment value and annual compounded return show attractive historical performance. However, the maximum drawdown and annual volatility show that this performance was achieved with meaningful risk.

Limitations
-----------
This analysis is based on historical price data and adjusted closing prices. It does not include a full fundamental valuation, macroeconomic analysis, competitor comparison, dividend policy review, or forward-looking forecast. Therefore, the results should be interpreted as a historical return and risk analysis rather than a complete investment recommendation.

Conclusion
----------
Based on the historical return analysis, Tesco appears to have provided strong cumulative performance for investors over the period analysed. However, the investment also involved volatility and downside risk, meaning the positive return should be assessed alongside the risk required to achieve it.
"""


# --------------------------------------------------
# 19. Define output file paths for the conclusion
# --------------------------------------------------

conclusion_txt_file = os.path.join(
    phase6_output_folder,
    "tesco_professional_investment_conclusion.txt"
)

conclusion_md_file = os.path.join(
    phase6_output_folder,
    "tesco_professional_investment_conclusion.md"
)


# --------------------------------------------------
# 20. Save the conclusion as a TXT file
# --------------------------------------------------

with open(conclusion_txt_file, "w", encoding="utf-8") as file:
    file.write(investment_conclusion)


# --------------------------------------------------
# 21. Save the conclusion as a Markdown file
# --------------------------------------------------

with open(conclusion_md_file, "w", encoding="utf-8") as file:
    file.write(investment_conclusion)


# --------------------------------------------------
# 22. Print Phase 6 Step 4 checks
# --------------------------------------------------

print("\nPhase 6 Step 4 complete.")
print("------------------------")

print("\nProfessional investment conclusion:")
print(investment_conclusion)

print("\nConclusion TXT file created:")
print(os.path.exists(conclusion_txt_file))

print("\nConclusion Markdown file created:")
print(os.path.exists(conclusion_md_file))

# --------------------------------------------------
# 23. Create a list of required Phase 6 output files
# --------------------------------------------------

phase6_required_files = [
    interpretation_csv_file,
    interpretation_txt_file,
    dashboard_summary_file,
    conclusion_txt_file,
    conclusion_md_file
]


# --------------------------------------------------
# 24. Check whether each required Phase 6 file exists
# --------------------------------------------------

phase6_file_checks = []

for file_path in phase6_required_files:
    phase6_file_checks.append(
        {
            "File Path": file_path,
            "Exists": os.path.exists(file_path)
        }
    )


# --------------------------------------------------
# 25. Convert the file checks into a DataFrame
# --------------------------------------------------

phase6_file_checklist_df = pd.DataFrame(phase6_file_checks)


# --------------------------------------------------
# 26. Save the Phase 6 file checklist as a CSV file
# --------------------------------------------------

phase6_file_checklist_file = os.path.join(
    phase6_output_folder,
    "tesco_phase6_file_checklist.csv"
)

phase6_file_checklist_df.to_csv(phase6_file_checklist_file, index=False)


# --------------------------------------------------
# 27. Print Phase 6 Step 5 checks
# --------------------------------------------------

print("\nPhase 6 Step 5 complete.")
print("------------------------")

print("\nPhase 6 file checklist:")
print(phase6_file_checklist_df)

print("\nPhase 6 file checklist CSV created:")
print(os.path.exists(phase6_file_checklist_file))

# --------------------------------------------------
# 28. Create a GitHub-style project summary
# --------------------------------------------------

github_project_summary = f"""
# Project Atlas: Tesco PLC Return Analysis

## Project Objective

This project analyses Tesco PLC's historical share-price performance using Python. The aim is to calculate return, risk, drawdown, volatility, and investment-growth metrics, then convert the results into a clear investment interpretation suitable for a finance portfolio project.

## Tools Used

- Python
- pandas
- matplotlib
- CSV files
- Markdown
- Visual Studio Code

## Data Used

The analysis uses Tesco PLC historical price data, with returns calculated from adjusted closing prices. Adjusted close was used because it accounts for dividends and corporate actions, making it more suitable for investment return analysis than raw closing price alone.

## Key Outputs Created

- Clean investment value chart
- Drawdown chart
- Daily returns distribution chart
- Rolling 30-day annualised volatility chart
- Summary metrics table
- Enhanced Phase 5 dataset
- Investment interpretation statements
- Dashboard summary table
- Professional investment conclusion

## Key Investment Findings

A hypothetical £100 investment in Tesco increased to {final_investment_value} over the analysis period. The total return was {total_return}, while the annual compounded return was {annual_compounded_return}.

Tesco also showed meaningful risk. Annualised volatility was {annual_volatility}, and the maximum drawdown was {maximum_drawdown}. This means the investment delivered strong cumulative growth, but investors would have needed to tolerate periods of price weakness and volatility.

The best daily return was {best_daily_return}, while the worst daily return was {worst_daily_return}, showing that the share experienced both positive and negative short-term price shocks.

## Professional Interpretation

Overall, the analysis suggests that Tesco delivered a strong positive historical investment outcome over the period studied. However, the return was achieved with meaningful volatility and downside risk. Therefore, the results should be interpreted as a historical risk-return analysis rather than a complete investment recommendation.

## Limitations

This project is based on historical price data only. It does not include full fundamental valuation, financial statement analysis, macroeconomic analysis, competitor benchmarking, or forward-looking forecasting. Future improvements could include valuation ratios, dividend analysis, market comparison, and benchmark-relative performance.

## Skills Demonstrated

- Python scripting
- Data loading and cleaning
- Return calculation
- Volatility analysis
- Drawdown analysis
- Rolling-window calculations
- Data visualisation
- CSV output generation
- Markdown report creation
- Investment interpretation
- Finance project structuring
"""


# --------------------------------------------------
# 29. Define the GitHub summary output file path
# --------------------------------------------------

github_summary_file = os.path.join(
    phase6_output_folder,
    "tesco_github_project_summary.md"
)


# --------------------------------------------------
# 30. Save the GitHub-style project summary
# --------------------------------------------------

with open(github_summary_file, "w", encoding="utf-8") as file:
    file.write(github_project_summary)


# --------------------------------------------------
# 31. Print Phase 6 Step 6 checks
# --------------------------------------------------

print("\nPhase 6 Step 6 complete.")
print("------------------------")

print("\nGitHub-style project summary created:")
print(os.path.exists(github_summary_file))

print("\nGitHub summary file path:")
print(github_summary_file)

# --------------------------------------------------
# 32. Create the documentation folder if it does not exist
# --------------------------------------------------

documentation_folder = "08_Documentation"

os.makedirs(documentation_folder, exist_ok=True)


# --------------------------------------------------
# 33. Create the Phase 6 handover text
# --------------------------------------------------

phase6_handover = f"""
PROJECT ATLAS - PHASE 6 HANDOVER

CURRENT PHASE
Phase 6 - Investment Interpretation and Dashboard Improvement

STATUS
Complete

OBJECTIVE
Improve the written investment interpretation, refine the dashboard/report structure, and begin turning the Tesco PLC return analysis into a more professional portfolio-style investment project.

INPUT FILES USED

* 05_Visual_Outputs/tesco_phase5_enhanced_data.csv
* 05_Visual_Outputs/tesco_summary_metrics.csv

SCRIPT CREATED

* 01_Python_Scripts/investment_interpretation_dashboard.py

FILES CREATED

* 09_Phase_Outputs/Phase_06_Investment_Interpretation/tesco_investment_interpretation_statements.csv
* 09_Phase_Outputs/Phase_06_Investment_Interpretation/tesco_investment_interpretation_summary.txt
* 09_Phase_Outputs/Phase_06_Investment_Interpretation/tesco_dashboard_summary_table.csv
* 09_Phase_Outputs/Phase_06_Investment_Interpretation/tesco_professional_investment_conclusion.txt
* 09_Phase_Outputs/Phase_06_Investment_Interpretation/tesco_professional_investment_conclusion.md
* 09_Phase_Outputs/Phase_06_Investment_Interpretation/tesco_phase6_file_checklist.csv
* 09_Phase_Outputs/Phase_06_Investment_Interpretation/tesco_github_project_summary.md
* 08_Documentation/handover_phase_06.txt

PACKAGES USED

* pandas
* os

KEY CALCULATIONS AND OUTPUTS COMPLETED

* Loaded the Phase 5 enhanced Tesco dataset.
* Loaded the Phase 5 summary metrics table.
* Created a dedicated Phase 6 output folder.
* Converted summary metrics into a Python dictionary.
* Stored key metrics in separate variables.
* Created professional investment interpretation statements.
* Saved investment interpretation statements as a CSV file.
* Saved investment interpretation statements as a TXT file.
* Created a dashboard-style summary table.
* Saved the dashboard summary table as a CSV file.
* Created a professional written investment conclusion.
* Saved the professional investment conclusion as TXT and Markdown files.
* Created a Phase 6 file checklist.
* Saved the Phase 6 checklist as a CSV file.
* Created a GitHub-style project summary.
* Saved the GitHub-style project summary as a Markdown file.
* Created this Phase 6 handover documentation file.

VERIFIED RESULTS

* Average daily return: {average_daily_return}
* Daily volatility: {daily_volatility}
* Annual average return: {annual_average_return}
* Annual volatility: {annual_volatility}
* Total return: {total_return}
* Annual compounded return: {annual_compounded_return}
* Best daily return: {best_daily_return}
* Worst daily return: {worst_daily_return}
* Maximum drawdown: {maximum_drawdown}
* Final £100 investment value: {final_investment_value}

FINAL FILE CHECKS

All required Phase 6 output files were checked using os.path.exists().

The following core Phase 6 files returned True:

* tesco_investment_interpretation_statements.csv
* tesco_investment_interpretation_summary.txt
* tesco_dashboard_summary_table.csv
* tesco_professional_investment_conclusion.txt
* tesco_professional_investment_conclusion.md
* tesco_phase6_file_checklist.csv
* tesco_github_project_summary.md

PYTHON SKILLS LEARNED

* Loading multiple CSV files into pandas.
* Converting a DataFrame into a dictionary using dict() and zip().
* Extracting values from a dictionary using metric names.
* Creating structured interpretation tables using lists of dictionaries.
* Creating dashboard-style summary tables.
* Saving pandas DataFrames as CSV files.
* Writing longer TXT and Markdown files with open() and file.write().
* Using f-strings to insert calculated values into written analysis.
* Creating file paths with os.path.join().
* Checking whether files exist with os.path.exists().
* Creating a final project handover file.

KNOWN ISSUES AND NOTES

* Tesco price data from Yahoo Finance is shown in pence rather than pounds.
* Adjusted Close was used for returns because it accounts for dividends and corporate actions.
* Annual average return is arithmetic and differs from annual compounded return.
* Volatility was annualised using 252 trading days.
* Rolling volatility was calculated using a 30-trading-day rolling window.
* Maximum drawdown measures the largest fall from a previous peak.
* The analysis is historical and price-based.
* The project is not yet a full investment recommendation because it does not include fundamental valuation, competitor benchmarking, macroeconomic analysis, or forward-looking forecasts.
* No unresolved Python errors remain.

CURRENT PROJECT STATUS
Phase 6 is complete.

NEXT PHASE
Phase 7 - Benchmark Comparison and Relative Performance Analysis

NEXT TASK
Compare Tesco PLC's performance against a relevant benchmark, such as the FTSE 100, to assess whether Tesco outperformed or underperformed the wider UK equity market.

NEXT CHAT PROMPT
Continue Project Atlas from the Phase 6 handover.

Begin Phase 7: Benchmark Comparison and Relative Performance Analysis. Assume I am still a Python beginner. Teach one step at a time, explain every new line in plain English, and wait for me to run and verify each step before continuing.
"""


# --------------------------------------------------
# 34. Define the Phase 6 handover file path
# --------------------------------------------------

phase6_handover_file = os.path.join(
    documentation_folder,
    "handover_phase_06.txt"
)


# --------------------------------------------------
# 35. Save the Phase 6 handover file
# --------------------------------------------------

with open(phase6_handover_file, "w", encoding="utf-8") as file:
    file.write(phase6_handover)


# --------------------------------------------------
# 36. Print Phase 6 Step 7 checks
# --------------------------------------------------

print("\nPhase 6 Step 7 complete.")
print("------------------------")

print("\nPhase 6 handover file created:")
print(os.path.exists(phase6_handover_file))

print("\nPhase 6 handover file path:")
print(phase6_handover_file)