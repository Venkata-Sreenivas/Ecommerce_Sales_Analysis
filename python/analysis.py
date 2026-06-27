import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect
conn = sqlite3.connect("database/ecommerce.db")

# -------------------------------
# Revenue by Product
# -------------------------------
query = """
SELECT
    p.product_name,
    p.category,
    SUM(oi.quantity) AS Quantity_Sold,
    ROUND(SUM(oi.quantity * p.price),2) AS Revenue
FROM order_items oi
JOIN products p
ON oi.product_id=p.product_id
GROUP BY p.product_id
ORDER BY Revenue DESC;
"""

sales_df = pd.read_sql_query(query, conn)

print(sales_df.head())

# -------------------------------
# Top 10 Products
# -------------------------------
top10 = sales_df.head(10)

plt.figure(figsize=(12,6))

plt.bar(top10["product_name"], top10["Revenue"])

plt.title("Top 10 Products by Revenue")

plt.xlabel("Product")

plt.ylabel("Revenue")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("output/top10_products.png")

plt.show()

# -------------------------------
# Monthly Revenue
# -------------------------------

monthly_query = """
SELECT
strftime('%Y-%m',o.order_date) Month,
ROUND(SUM(oi.quantity*p.price),2) Revenue
FROM orders o
JOIN order_items oi
ON o.order_id=oi.order_id
JOIN products p
ON oi.product_id=p.product_id
GROUP BY Month
ORDER BY Month;
"""

monthly_df = pd.read_sql_query(monthly_query, conn)

plt.figure(figsize=(12,6))

plt.plot(monthly_df["Month"],
         monthly_df["Revenue"],
         marker="o")

plt.title("Monthly Revenue Trend")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("output/monthly_revenue.png")

plt.show()

# -------------------------------
# Category Revenue
# -------------------------------

category_query = """
SELECT
category,
ROUND(SUM(oi.quantity*p.price),2) Revenue
FROM order_items oi
JOIN products p
ON oi.product_id=p.product_id
GROUP BY category
ORDER BY Revenue DESC;
"""

category_df = pd.read_sql_query(category_query, conn)

plt.figure(figsize=(10,6))

plt.bar(category_df["category"],
        category_df["Revenue"])

plt.title("Revenue by Category")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("output/category_revenue.png")

plt.show()

conn.close()

print("Analysis Completed Successfully!")