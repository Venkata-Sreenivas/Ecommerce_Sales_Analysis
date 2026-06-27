import sqlite3
from faker import Faker
import random

# ----------------------------------------
# Create Faker object
# ----------------------------------------
fake = Faker()

# ----------------------------------------
# Product Categories
# ----------------------------------------
categories = [
    "Electronics",
    "Clothing",
    "Home & Kitchen",
    "Books",
    "Sports",
    "Beauty",
    "Toys",
    "Groceries"
]

# ----------------------------------------
# Product Names
# ----------------------------------------
product_names = [
    "Laptop",
    "Smartphone",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Headphones",
    "Smart Watch",
    "Shoes",
    "T-Shirt",
    "Jeans",
    "Mixer",
    "Vacuum Cleaner",
    "Water Bottle",
    "Cricket Bat",
    "Football",
    "Notebook",
    "Backpack",
    "Coffee Maker",
    "Bluetooth Speaker",
    "Gaming Chair"
]

# ----------------------------------------
# Connect to SQLite Database
# ----------------------------------------
conn = sqlite3.connect("database/ecommerce.db")
cursor = conn.cursor()

print("=" * 50)
print("Connected to SQLite Database Successfully!")
print("=" * 50)

# ----------------------------------------
# Delete Existing Data
# ----------------------------------------
cursor.execute("DELETE FROM order_items")
cursor.execute("DELETE FROM orders")
cursor.execute("DELETE FROM customers")
cursor.execute("DELETE FROM products")

conn.commit()

print("Old Data Deleted Successfully!\n")

# ========================================
# Generate Customers
# ========================================

print("Generating Customers...")

for customer_id in range(1, 1001):

    customer_name = fake.name()

    email = fake.unique.email()

    city = fake.city()

    state = fake.state()

    signup_date = fake.date_between(
        start_date="-3y",
        end_date="today"
    )

    cursor.execute("""
        INSERT INTO customers
        (
            customer_id,
            customer_name,
            email,
            city,
            state,
            signup_date
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """,
    (
        customer_id,
        customer_name,
        email,
        city,
        state,
        signup_date
    ))

conn.commit()

print("1000 Customers Inserted Successfully!\n")

# ========================================
# Generate Products
# ========================================

print("Generating Products...")

for product_id in range(1, 501):

    product_name = random.choice(product_names)

    category = random.choice(categories)

    price = round(random.uniform(100, 50000), 2)

    cursor.execute("""
        INSERT INTO products
        (
            product_id,
            product_name,
            category,
            price
        )
        VALUES (?, ?, ?, ?)
    """,
    (
        product_id,
        product_name,
        category,
        price
    ))

conn.commit()

print("Generating Orders...")

for order_id in range(1, 5001):

    customer_id = random.randint(1, 1000)

    order_date = fake.date_between(
        start_date="-2y",
        end_date="today"
    )

    cursor.execute("""
        INSERT INTO orders
        (
            order_id,
            customer_id,
            order_date
        )
        VALUES (?, ?, ?)
    """,
    (
        order_id,
        customer_id,
        order_date
    ))

conn.commit()

print("5000 Orders Inserted Successfully!\n")

# ========================================
# Generate Order Items
# ========================================

print("Generating Order Items...")

# Delete existing order items
cursor.execute("DELETE FROM order_items")
conn.commit()

order_item_id = 1

# Each order will have between 1 and 5 products
for order_id in range(1, 5001):

    number_of_products = random.randint(1, 5)

    # Prevent duplicate products in the same order
    selected_products = random.sample(range(1, 501), number_of_products)

    for product_id in selected_products:

        quantity = random.randint(1, 5)

        cursor.execute("""
            INSERT INTO order_items
            (
                order_item_id,
                order_id,
                product_id,
                quantity
            )
            VALUES (?, ?, ?, ?)
        """,
        (
            order_item_id,
            order_id,
            product_id,
            quantity
        ))

        order_item_id += 1

conn.commit()

print(f"{order_item_id - 1} Order Items Inserted Successfully!\n")

# ========================================
# Close Connection
# ========================================

conn.close()

print("=" * 50)
print("Database Connection Closed!")
print("=" * 50)