import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("retail_sales.csv")

# Create Total Sales column
df["TotalSales"] = df["Price"] * df["Quantity"]

print("First 5 Rows")
print(df.head())

print("\nDataset Info")
df.info()

print("\nStatistical Summary")
print(df.describe())

print("\nTotal Sales:", df["TotalSales"].sum())

print("\nSales by Category")
print(df.groupby("Category")["TotalSales"].sum())

print("\nSales by City")
print(df.groupby("City")["TotalSales"].sum())

# Sales by Category
plt.figure(figsize=(6,4))
df.groupby("Category")["TotalSales"].sum().plot(kind="bar")
plt.title("Sales by Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.close()

# Sales by City
plt.figure(figsize=(6,4))
df.groupby("City")["TotalSales"].sum().plot(kind="bar")
plt.title("Sales by City")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_by_city.png")
plt.close()

# Price Distribution
plt.figure(figsize=(6,4))
plt.hist(df["Price"], bins=8, edgecolor="black")
plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.savefig("price_distribution.png")
plt.close()

# Quantity Box Plot
plt.figure(figsize=(6,4))
plt.boxplot(df["Quantity"])
plt.title("Quantity Box Plot")
plt.savefig("quantity_boxplot.png")
plt.close()

print("\nRetail Sales Analysis Completed Successfully!")