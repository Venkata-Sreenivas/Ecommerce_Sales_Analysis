import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("database/ecommerce.db")

# -------------------------
# Total Revenue
# -------------------------
revenue = pd.read_sql("""
SELECT ROUND(SUM(oi.quantity*p.price),2) Revenue
FROM order_items oi
JOIN products p
ON oi.product_id=p.product_id;
""", conn)

# -------------------------
# Orders
# -------------------------
orders = pd.read_sql("""
SELECT COUNT(*) TotalOrders
FROM orders;
""", conn)

# -------------------------
# Customers
# -------------------------
customers = pd.read_sql("""
SELECT COUNT(*) TotalCustomers
FROM customers;
""", conn)

print("="*50)
print("E-COMMERCE SALES DASHBOARD")
print("="*50)

print("\nTotal Revenue")
print(revenue)

print("\nTotal Orders")
print(orders)

print("\nTotal Customers")
print(customers)

conn.close()