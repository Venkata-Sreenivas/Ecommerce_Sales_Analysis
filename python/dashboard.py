import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Ecommerce Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Ecommerce Sales Dashboard")

# --------------------------
# Connect Database
# --------------------------

conn = sqlite3.connect("database/ecommerce.db")

# --------------------------
# KPI Cards
# --------------------------

revenue = pd.read_sql("""
SELECT ROUND(SUM(oi.quantity*p.price),2) AS Revenue
FROM order_items oi
JOIN products p
ON oi.product_id=p.product_id
""", conn)

orders = pd.read_sql("""
SELECT COUNT(*) AS Orders
FROM orders
""", conn)

customers = pd.read_sql("""
SELECT COUNT(*) AS Customers
FROM customers
""", conn)

products = pd.read_sql("""
SELECT COUNT(*) AS Products
FROM products
""", conn)

c1, c2, c3, c4 = st.columns(4)

c1.metric("💰 Revenue", f"₹{revenue.iloc[0,0]:,.0f}")
c2.metric("🛒 Orders", int(orders.iloc[0,0]))
c3.metric("👥 Customers", int(customers.iloc[0,0]))
c4.metric("📦 Products", int(products.iloc[0,0]))

st.divider()

# --------------------------
# Top Products
# --------------------------

top_products = pd.read_sql("""

SELECT
p.product_name,
SUM(oi.quantity) QuantitySold

FROM order_items oi

JOIN products p
ON oi.product_id=p.product_id

GROUP BY p.product_name

ORDER BY QuantitySold DESC

LIMIT 10

""", conn)

fig = px.bar(
    top_products,
    x="product_name",
    y="QuantitySold",
    title="Top Selling Products"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------
# Category Revenue
# --------------------------

category = pd.read_sql("""

SELECT
category,
ROUND(SUM(oi.quantity*p.price),2) Revenue

FROM order_items oi

JOIN products p
ON oi.product_id=p.product_id

GROUP BY category

""", conn)

fig2 = px.pie(
    category,
    names="category",
    values="Revenue",
    title="Revenue by Category"
)

st.plotly_chart(fig2, use_container_width=True)

# --------------------------
# Monthly Revenue
# --------------------------

monthly = pd.read_sql("""

SELECT

substr(order_date,1,7) Month,

ROUND(SUM(oi.quantity*p.price),2) Revenue

FROM orders o

JOIN order_items oi
ON o.order_id=oi.order_id

JOIN products p
ON oi.product_id=p.product_id

GROUP BY Month

ORDER BY Month

""", conn)

fig3 = px.line(
    monthly,
    x="Month",
    y="Revenue",
    markers=True,
    title="Monthly Revenue"
)

st.plotly_chart(fig3, use_container_width=True)

st.subheader("Top Products Data")

st.dataframe(top_products)

conn.close()