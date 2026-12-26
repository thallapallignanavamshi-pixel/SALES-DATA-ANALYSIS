
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# Create charts folder
os.makedirs("charts", exist_ok=True)

# 1. Load dataset
df = pd.read_csv("sales_data.csv")

print("\n===== ORIGINAL SALES DATA =====")
print(df.head())

# 2. Clean the data
df = df.drop_duplicates()

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

df = df.dropna(subset=["Date", "Product", "City"])

df["Quantity"] = df["Quantity"].fillna(0)
df["Price"] = df["Price"].fillna(0)

# 3. Calculate revenue
df["Sales"] = df["Quantity"] * df["Price"]

# 4. Display sales information
print("\n===== SALES SUMMARY =====")
print("Total Sales:", df["Sales"].sum())
print("Total Quantity:", df["Quantity"].sum())
print("Average Sales:", df["Sales"].mean())

# 5. Monthly sales analysis
df["Month"] = df["Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\n===== MONTHLY SALES =====")
print(monthly_sales)

monthly_sales.plot(kind="bar", title="Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Sales Amount")
plt.tight_layout()
plt.savefig("charts/monthly_sales.png")
plt.close()

# 6. Top-selling products
product_sales = df.groupby("Product")["Quantity"].sum()
product_sales = product_sales.sort_values(ascending=False)

print("\n===== TOP SELLING PRODUCTS =====")
print(product_sales)

product_sales.plot(kind="bar", title="Top Selling Products")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.tight_layout()
plt.savefig("charts/top_products.png")
plt.close()

# 7. City-wise sales
city_sales = df.groupby("City")["Sales"].sum()

print("\n===== CITY-WISE SALES =====")
print(city_sales)

city_sales.plot(kind="pie", autopct="%1.1f%%",
                title="Sales by City")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/city_sales.png")
plt.close()

# 8. Business insights
print("\n===== BUSINESS INSIGHTS =====")
print("Best Selling Product:", product_sales.idxmax())
print("Highest Revenue City:", city_sales.idxmax())
print("Best Sales Month:", monthly_sales.idxmax())

print("\nAnalysis Completed Successfully!")
