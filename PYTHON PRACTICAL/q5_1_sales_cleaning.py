# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

data = {
    "Order_ID":   [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015],
    "Date":       pd.date_range("2026-11-01", periods=15, freq="2D"),
    "Region":     ["North", "South", "East", "West", "North", "South", "East", "West",
                   "North", np.nan, "East", "West", "North", "South", "East"],
    "Category":   ["Electronics", "Furniture", "Electronics", "Clothing", "Furniture", "Clothing",
                   "Electronics", np.nan, "Clothing", "Furniture", "Electronics", "Clothing",
                   "Furniture", "Electronics", "Clothing"],
    "Product":    ["Phone", "Chair", "Laptop", "Shirt", "Desk", "Jeans", "TV", "Jacket",
                   "Shoes", "Sofa", "Tablet", "Scarf", "Shelf", "Camera", "Cap"],
    "Units_Sold": [10, 5, np.nan, 20, 3, 15, 4, 8, np.nan, 2, 6, 12, 7, 9, 25],
    "Unit_Price": [15000, 2500, 55000, 800, 7000, 1500, np.nan, 3000, 2000, 18000, 20000, 500, 3500, np.nan, 300],
}
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[0, 3]]], ignore_index=True)       # 2 duplicate rows

print("RAW DATA SHAPE:", df.shape)
print("Missing values:\n", df.isna().sum())
print("Duplicates:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates().reset_index(drop=True)

# Impute missing values
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

# Series arithmetic (index-aligned)
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCLEANED DATA:\n", df.to_string())

# loc / iloc
print("\nloc: North region, selected columns:\n", df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\niloc: first 3 rows, columns 0-3:\n", df.iloc[:3, :4])
print("\nloc: Total_Sales > 100000:\n", df.loc[df["Total_Sales"] > 100000, ["Product", "Total_Sales"]])

# Grouped summaries
print("\nBy Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nBy Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nDescribe:\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv("cleaned_sales.csv", index=False)
