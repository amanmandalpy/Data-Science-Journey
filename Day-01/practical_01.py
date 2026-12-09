# Project: online store sales analyzer

products = [
    {"name": "Laptop", "price": 40000, "quantity": 2},
    {"name": "Mobile", "price": 15000, "quantity": 5},
    {"name": "Headphone", "price": 2000, "quantity": 10},
    {"name": "keyboard", "price": 1500, "quantity": 4},
    {"name": "Mouse", "price": 500, "quantity": 8},
    {"name": "Monitor", "price": 12000, "quantity": 3},
]

total_sales = 0

for product in products:
    sales = product["price"] * product["quantity"]
    total_sales += sales

total_quantity = 0

for product in products:
    total_quantity += product["quantity"]

average_sales = total_sales / len(products)

most_expensive = max(products, key=lambda product: product["price"])

highest_revenue = max(
    products, key=lambda product: product["price"] * product["quantity"]
)

print("====SALES REPORT====")

print("Total sales:", total_sales)
print("Total quantity", total_quantity)
print("Average sales:", average_sales)
print("Most expensive product:", most_expensive)

print("Highest Revenue Product:", highest_revenue)
