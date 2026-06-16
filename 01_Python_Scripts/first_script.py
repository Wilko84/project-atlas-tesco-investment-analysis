import statistics
import pandas as pd
company_name = "Tesco PLC"
ticker = "TSCO.L"
analysis_years = 5
print("Company:", company_name)
print("Ticker:", ticker)
print("Analysis period:", analysis_years, "years")
example_share_price = 350.5
shares_owned = 7
investment_value = example_share_price * shares_owned / 100
print(f"Example investment value: £{investment_value:.2f}")
peer_companies = ["Sainsbury's", "Marks & Spencer", "Ocado"]
print("Peer companies:", peer_companies)
print("First peer:", peer_companies[0])
peer_companies.append("Morrisons")
print("Updated peers:", peer_companies)
print("Number of peers:", len(peer_companies))
print("Second peer:", peer_companies[1])
print("Peer comparison group:")
for company in peer_companies:
    print(company)
def calculate_investment_value(price_pence, number_of_shares):
    value_pounds = price_pence * number_of_shares / 100
    return value_pounds
calculated_value = calculate_investment_value(350.5, 12)
print(f"Calculated value: £{calculated_value:.2f}")
recent_prices = [345.2, 350.5, 357.1, 350.2]
average_price = statistics.mean(recent_prices)
print(f"Average share price: {average_price:.2f}p")
share_data = {
    "Company": ["Tesco", "Sainsbury's", "Marks & Spencer"],
    "Price": [350.5, 294.2, 389.6]
}
share_table = pd.DataFrame(share_data)
print(share_table)
print("Companies:")
print(share_table["Company"])

average_table_price = share_table["Price"].mean()
print(f"Average table price: {average_table_price:.2f}p")
share_table["Price (£)"] = share_table["Price"] / 100

print(share_table)
high_price_companies = share_table[share_table["Price"] > 350]

print("Companies priced above 350p:")
print(high_price_companies)