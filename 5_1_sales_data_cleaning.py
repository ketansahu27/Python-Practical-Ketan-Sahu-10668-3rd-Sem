"""
Name: Ketan Sahu
Roll Number: 10668-3rd-Sem
Unit: 5
Question Number: 5.1
Title: End-to-End Sales Data Cleaning & Aggregation
"""

import pandas as pd
import numpy as np

def main():
    data = [
        ["O001", "2026-01-02", "North", "Electronics", "Mouse", 3, 500],
        ["O002", "2026-01-03", "South", "Furniture", "Chair", 2, 2500],
        ["O003", "2026-01-04", "East", "Electronics", "Keyboard", 4, 900],
        ["O004", "2026-01-05", "West", "Stationery", "Notebook", 10, 60],
        ["O005", "2026-01-06", "North", "Furniture", "Desk", 1, 7000],
        ["O006", "2026-01-07", "South", "Electronics", "Monitor", 2, 8500],
        ["O007", "2026-01-08", "East", "Stationery", "Pen", 20, 15],
        ["O008", "2026-01-09", "West", "Furniture", "Shelf", 2, 3200],
        ["O009", "2026-01-10", "North", "Electronics", "Mouse", np.nan, 500],
        ["O010", "2026-01-11", "South", "Stationery", "Notebook", 8, np.nan],
        ["O011", "2026-01-12", "East", "Furniture", "Chair", 3, 2500],
        ["O012", "2026-01-13", "West", "Electronics", "Keyboard", 5, 900],
        ["O013", "2026-01-14", "North", "Stationery", "Pen", 15, 15],
        ["O014", "2026-01-15", "South", "Furniture", "Desk", 1, 7000],
        ["O015", "2026-01-16", "East", "Electronics", "Monitor", 1, 8500],
        ["O003", "2026-01-04", "East", "Electronics", "Keyboard", 4, 900],
        ["O006", "2026-01-07", "South", "Electronics", "Monitor", 2, 8500],
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(data, columns=columns)
    print("ORIGINAL DATA")
    print(df.to_string(index=False))

    df = df.drop_duplicates().copy()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Date"] = pd.to_datetime(df["Date"])

    # Series arithmetic and index alignment.
    units = df["Units_Sold"]
    prices = df["Unit_Price"]
    df["Total_Sales"] = units.mul(prices)

    print("\nCLEANED DATA")
    print(df.to_string(index=False))
    print("\nloc filter (North region):")
    print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
    print("\niloc first five rows:")
    print(df.iloc[:5])

    print("\nGROUPED SUMMARY BY REGION")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nGROUPED SUMMARY BY CATEGORY")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nDESCRIPTIVE STATISTICS")
    print(df.describe(include="all").to_string())

    df.to_csv("cleaned_sales.csv", index=False)
    print("\nSaved cleaned_sales.csv")

if __name__ == "__main__":
    main()
