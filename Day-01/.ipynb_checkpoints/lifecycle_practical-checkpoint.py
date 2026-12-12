# Day 1 - Data Science Lifecycle
# Practical: Monthly Sales Analysis

import csv

# Step 1: Data Collection
with open("monthly_sales.csv", "r") as file:
    reader = csv.DictReader(file)
    sales_data = list(reader)

print("DATA COLLECTION COMPLETED")

# Step 2: Data Cleaning
for row in sales_data:
    row["Price"] = float(row["Price"])
    row["Quantity"] = int(row["Quantity"])

print("DATA CLEANING COMPLETED")

# Step 3: Feature Engineering
for row in sales_data:
    row["Revenue"] = row["Price"] * row["Quantity"]

# Step 4: Data Analysis
total_revenue = sum(row["Revenue"] for row in sales_data)

total_products = sum(row["Quantity"] for row in sales_data)

average_revenue = total_revenue / len(sales_data)

highest_revenue_product = max(sales_data, key=lambda row: row["Revenue"])

# Step 5: Display Results
print("\n===== SALES ANALYSIS =====")

print("Total Revenue:", total_revenue)
print("Total Quantity:", total_products)
print("Average Revenue:", average_revenue)

print("Highest Revenue Product:", highest_revenue_product["Product"])
