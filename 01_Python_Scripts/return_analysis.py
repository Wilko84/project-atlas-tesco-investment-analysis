import pandas as pd
import matplotlib.pyplot as plt
import os
tesco_data = pd.read_csv("02_Raw_Data/tesco_price_data_raw.csv")
tesco_data["Date"] = pd.to_datetime(tesco_data["Date"])
tesco_data.set_index("Date", inplace=True)
tesco_data["Daily Return"] = tesco_data["Adj Close"].pct_change()
tesco_data.dropna(subset=["Daily Return"], inplace=True)
print(tesco_data.head())
average_daily_return = tesco_data["Daily Return"].mean()

print(f"Average daily return: {average_daily_return:.4%}")
daily_volatility = tesco_data["Daily Return"].std()

print(f"Daily volatility: {daily_volatility:.4%}")
annual_average_return = average_daily_return * 252

print(f"Annual average return: {annual_average_return:.2%}")
annual_volatility = daily_volatility * (252 ** 0.5)

print(f"Annual volatility: {annual_volatility:.2%}")
total_return = (1 + tesco_data["Daily Return"]).prod() - 1

print(f"Total return: {total_return:.2%}")
annual_compounded_return = (1 + total_return) ** (252 / len(tesco_data)) - 1

print(f"Annual compounded return: {annual_compounded_return:.2%}")
best_daily_return = tesco_data["Daily Return"].max()

print(f"Best daily return: {best_daily_return:.2%}")
best_return_date = tesco_data["Daily Return"].idxmax()

print("Best return date:", best_return_date.date())
worst_daily_return = tesco_data["Daily Return"].min()

print(f"Worst daily return: {worst_daily_return:.2%}")
worst_return_date = tesco_data["Daily Return"].idxmin()

print("Worst return date:", worst_return_date.date())
positive_days = (tesco_data["Daily Return"] > 0).sum()

print("Positive-return days:", positive_days)
negative_days = (tesco_data["Daily Return"] < 0).sum()

print("Negative-return days:", negative_days)
zero_return_days = (tesco_data["Daily Return"] == 0).sum()

print("Zero-return days:", zero_return_days)
positive_day_percentage = positive_days / len(tesco_data)

print(f"Positive-day percentage: {positive_day_percentage:.2%}")
negative_day_percentage = negative_days / len(tesco_data)

print(f"Negative-day percentage: {negative_day_percentage:.2%}")
zero_return_percentage = zero_return_days / len(tesco_data)

print(f"Zero-return percentage: {zero_return_percentage:.2%}")
tesco_data["Cumulative Return"] = (1 + tesco_data["Daily Return"]).cumprod() - 1

print(tesco_data[["Daily Return", "Cumulative Return"]].tail())
tesco_data["Investment Value"] = 100 * (1 + tesco_data["Cumulative Return"])

print(tesco_data[["Cumulative Return", "Investment Value"]].tail())

tesco_data["Running Peak"] = tesco_data["Investment Value"].cummax()

print(tesco_data[["Investment Value", "Running Peak"]].tail())
tesco_data["Drawdown"] = (
    tesco_data["Investment Value"] / tesco_data["Running Peak"]
) - 1

print(tesco_data[["Investment Value", "Running Peak", "Drawdown"]].tail())
maximum_drawdown = tesco_data["Drawdown"].min()

print(f"Maximum drawdown: {maximum_drawdown:.2%}")
maximum_drawdown_date = tesco_data["Drawdown"].idxmin()

print("Maximum drawdown date:", maximum_drawdown_date.date())

output_path = "03_Processed_Data/tesco_return_analysis.csv"

tesco_data.to_csv(output_path)

print("Return analysis saved to:", output_path)

excel_output_path = "03_Processed_Data/tesco_return_analysis.xlsx"

tesco_data.to_excel(excel_output_path)

print("Excel return analysis saved to:", excel_output_path)

plt.figure(figsize=(10, 6))

plt.plot(tesco_data.index, tesco_data["Investment Value"])

plt.title("Tesco £100 Investment Value")
plt.xlabel("Date")
plt.ylabel("Investment Value (£)")

plt.savefig("03_Processed_Data/tesco_investment_value_chart.png")

print("Investment value chart saved.")

plt.figure(figsize=(10, 6))

plt.plot(tesco_data.index, tesco_data["Drawdown"])

plt.title("Tesco Drawdown")
plt.xlabel("Date")
plt.ylabel("Drawdown")

plt.savefig("03_Processed_Data/tesco_drawdown_chart.png")

print("Drawdown chart saved.")

output_files = [
    "03_Processed_Data/tesco_return_analysis.csv",
    "03_Processed_Data/tesco_return_analysis.xlsx",
    "03_Processed_Data/tesco_investment_value_chart.png",
    "03_Processed_Data/tesco_drawdown_chart.png",
]

print("\nFinal file checks:")

for file in output_files:
    print(file, "exists:", os.path.exists(file))