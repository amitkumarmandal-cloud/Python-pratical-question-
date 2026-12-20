# Name: Amit Kumar Mandal
# ERP/Roll No: 10169
# Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd

data = [
    [1001, "2026-01-02", "North", "Electronics", "Mouse", 4, 500],
    [1002, "2026-01-03", "South", "Furniture", "Chair", 2, 2500],
    [1003, "2026-01-04", "East", "Electronics", "Keyboard", 3, 900],
    [1004, "2026-01-05", "West", "Stationery", "Notebook", 10, 50],
    [1005, "2026-01-06", "North", "Furniture", "Table", 1, 5000],
    [1006, "2026-01-07", "South", "Electronics", "Monitor", 2, 7000],
    [1007, "2026-01-08", "East", "Stationery", "Pen", 20, 10],
    [1008, "2026-01-09", "West", "Furniture", "Chair", 3, 2500],
    [1009, "2026-01-10", "North", "Electronics", "Mouse", None, 500],
    [1010, "2026-01-11", "South", "Stationery", "Notebook", 8, None],
    [1011, "2026-01-12", "East", "Furniture", "Table", 2, 5000],
    [1012, "2026-01-13", "West", "Electronics", "Keyboard", 5, 900],
    [1013, "2026-01-14", "North", "Stationery", "Pen", 15, 10],
    [1014, "2026-01-15", "South", "Furniture", "Chair", 1, 2500],
    [1015, "2026-01-16", "East", "Electronics", "Monitor", 1, 7000],
    [1001, "2026-01-02", "North", "Electronics", "Mouse", 4, 500],
    [1008, "2026-01-09", "West", "Furniture", "Chair", 3, 2500]
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)

print("--- ORIGINAL DATA ---")
print(df.to_string(index=False))
print("\nMissing values before cleaning:\n", df.isna().sum())

df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Date"] = pd.to_datetime(df["Date"])

# Series arithmetic creates Total_Sales.
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price

print("\n--- CLEANED DATA ---")
print(df.to_string(index=False))
print("\nUsing loc (North region):")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\nUsing iloc (first five rows):")
print(df.iloc[:5])

print("\nGrouped summary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nGrouped summary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescriptive statistics:")
print(df["Total_Sales"].describe())

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
