import sqlite3
import pandas as pd

conn = sqlite3.connect("database/ecommerce.db")

query = """
SELECT
    p.product_name,
    p.category,
    SUM(oi.quantity) Quantity_Sold,
    ROUND(SUM(oi.quantity*p.price),2) Revenue
FROM order_items oi
JOIN products p
ON oi.product_id=p.product_id
GROUP BY p.product_id
ORDER BY Revenue DESC;
"""

df = pd.read_sql_query(query, conn)

df.to_csv(
    "output/product_sales_report.csv",
    index=False
)

print("CSV Report Exported Successfully!")

conn.close()