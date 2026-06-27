import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("database/ecommerce.db")

# ----------------------------
# KPI 1: Total Revenue
# ----------------------------
revenue_query = """
SELECT ROUND(SUM(oi.quantity * p.price),2) AS Total_Revenue
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id;
"""

total_revenue = pd.read_sql_query(revenue_query, conn)

# ----------------------------
# KPI 2: Average Order Value
# ----------------------------
aov_query = """
SELECT ROUND(AVG(order_total),2) AS Average_Order_Value
FROM (
    SELECT
        o.order_id,
        SUM(oi.quantity * p.price) AS order_total
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    JOIN products p
        ON oi.product_id = p.product_id
    GROUP BY o.order_id
);
"""

aov = pd.read_sql_query(aov_query, conn)

# ----------------------------
# KPI 3: Top Customer
# ----------------------------
top_customer_query = """
SELECT
    c.customer_name,
    ROUND(SUM(oi.quantity * p.price),2) AS Total_Spent
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
JOIN order_items oi
ON o.order_id = oi.order_id
JOIN products p
ON oi.product_id = p.product_id
GROUP BY c.customer_id
ORDER BY Total_Spent DESC
LIMIT 1;
"""

top_customer = pd.read_sql_query(top_customer_query, conn)

print("=" * 50)
print(" BUSINESS REPORT ")
print("=" * 50)

print("\nTotal Revenue")
print(total_revenue)

print("\nAverage Order Value")
print(aov)

print("\nTop Customer")
print(top_customer)

conn.close()