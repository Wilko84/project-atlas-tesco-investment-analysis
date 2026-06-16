import yfinance as yf
ticker = "TSCO.L"

print("Downloading data for:", ticker)

tesco_data = yf.download(
    ticker,
    period="5y",
    auto_adjust=False,
    multi_level_index=False
)

print("\nFirst five rows:")

print(tesco_data.head())

file_path = "02_Raw_Data/tesco_price_data_raw.csv"

tesco_data.to_csv(file_path)

excel_file_path = "02_Raw_Data/tesco_stock_data.xlsx"

tesco_data.to_excel(excel_file_path)

print("Excel file saved to:", excel_file_path)

print("Data saved to:", file_path)
print("Number of rows:", len(tesco_data))
print("Column names:", list(tesco_data.columns))
print("Missing values:")
print(tesco_data.isnull().sum())
print("First date:", tesco_data.index.min())
print("Last date:", tesco_data.index.max())
print("\nDownload completed successfully.")