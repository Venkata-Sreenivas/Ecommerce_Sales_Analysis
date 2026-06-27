SELECT COUNT(*) AS Total_Customers
FROM customers;

SELECT COUNT(*) AS Total_Products
FROM products;

SELECT COUNT(*) AS Total_Orders
FROM orders;

SELECT COUNT(*) AS Total_Order_Items
FROM order_items;

SELECT
    p.product_name,
    SUM(oi.quantity) AS Total_Quantity_Sold
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
GROUP BY p.product_id, p.product_name
ORDER BY Total_Quantity_Sold DESC
LIMIT 10;

SELECT
    customer_id,
    COUNT(order_id) AS Total_Orders
FROM orders
GROUP BY customer_id
ORDER BY Total_Orders DESC
LIMIT 10;

SELECT
    p.product_name,
    SUM(oi.quantity * p.price) AS Revenue
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
GROUP BY p.product_id, p.product_name
ORDER BY Revenue DESC
LIMIT 10;

SELECT
    p.category,
    ROUND(SUM(oi.quantity * p.price), 2) AS Revenue
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY Revenue DESC;

SELECT
    strftime('%Y-%m', o.order_date) AS Month,
    ROUND(SUM(oi.quantity * p.price), 2) AS Revenue
FROM orders o
JOIN order_items oi
ON o.order_id = oi.order_id
JOIN products p
ON oi.product_id = p.product_id
GROUP BY Month
ORDER BY Month;

SELECT
    c.customer_name,
    ROUND(SUM(oi.quantity * p.price), 2) AS Total_Spent
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
JOIN order_items oi
ON o.order_id = oi.order_id
JOIN products p
ON oi.product_id = p.product_id
GROUP BY c.customer_id, c.customer_name
ORDER BY Total_Spent DESC
LIMIT 10;

SELECT
    ROUND(AVG(order_total), 2) AS Average_Order_Value
FROM
(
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

SELECT
c.customer_name,
ROUND(SUM(oi.quantity*p.price),2) AS TotalSpent
FROM customers c
JOIN orders o
ON c.customer_id=o.customer_id
JOIN order_items oi
ON o.order_id=oi.order_id
JOIN products p
ON oi.product_id=p.product_id
GROUP BY c.customer_id
ORDER BY TotalSpent DESC
LIMIT 10;

SELECT
category,
ROUND(SUM(oi.quantity*p.price),2) Revenue
FROM order_items oi
JOIN products p
ON oi.product_id=p.product_id
GROUP BY category
ORDER BY Revenue DESC;

SELECT
customer_id,
COUNT(order_id) TotalOrders
FROM orders
GROUP BY customer_id
ORDER BY TotalOrders DESC;

SELECT
AVG(quantity)
FROM order_items;

SELECT *
FROM products
ORDER BY price DESC
LIMIT 20;