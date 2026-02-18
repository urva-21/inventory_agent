# Database file for inventory management
# This file handles all database operations

import sqlite3
from datetime import datetime

# Function to create database and tables
def setup_database():
    conn = sqlite3.connect("inventory.db")
    cur = conn.cursor()
    
    # Create products table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            quantity INTEGER,
            price REAL
        )
    """)
    
    # Create sales table to track all sales
    cur.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER,
            product_name TEXT,
            quantity_sold INTEGER,
            total_amount REAL,
            sale_date TEXT
        )
    """)
    
    conn.commit()
    conn.close()

# Call setup when file is imported
setup_database()

# Add a new product to inventory
def add_product(name, quantity, price):
    conn = sqlite3.connect("inventory.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO products (name, quantity, price) VALUES (?, ?, ?)", 
                (name, quantity, price))
    conn.commit()
    conn.close()

# Get all products from database
def view_products():
    conn = sqlite3.connect("inventory.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM products")
    rows = cur.fetchall()
    conn.close()
    return rows

# Update product details
def update_product(id, name, quantity, price):
    conn = sqlite3.connect("inventory.db")
    cur = conn.cursor()
    cur.execute("""
        UPDATE products
        SET name=?, quantity=?, price=?
        WHERE id=?
    """, (name, quantity, price, id))
    conn.commit()
    conn.close()

# Delete a product from inventory
def delete_product(id):
    conn = sqlite3.connect("inventory.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM products WHERE id=?", (id,))
    conn.commit()
    conn.close()

# Update stock quantity only
def update_stock(product_id, new_quantity):
    conn = sqlite3.connect("inventory.db")
    cur = conn.cursor()
    cur.execute("UPDATE products SET quantity=? WHERE id=?", (new_quantity, product_id))
    conn.commit()
    conn.close()

# Get single product by ID
def get_product_by_id(product_id):
    conn = sqlite3.connect("inventory.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM products WHERE id=?", (product_id,))
    product = cur.fetchone()
    conn.close()
    return product

# Record a sale
def record_sale(product_id, product_name, quantity_sold, total_amount):
    conn = sqlite3.connect("inventory.db")
    cur = conn.cursor()
    
    # Get current date and time
    sale_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Insert sale record
    cur.execute("""
        INSERT INTO sales (product_id, product_name, quantity_sold, total_amount, sale_date)
        VALUES (?, ?, ?, ?, ?)
    """, (product_id, product_name, quantity_sold, total_amount, sale_date))
    
    conn.commit()
    conn.close()

# Get all sales history
def view_sales():
    conn = sqlite3.connect("inventory.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM sales ORDER BY sale_date DESC")
    rows = cur.fetchall()
    conn.close()
    return rows

# Get total sales amount
def get_total_sales():
    conn = sqlite3.connect("inventory.db")
    cur = conn.cursor()
    cur.execute("SELECT SUM(total_amount) FROM sales")
    total = cur.fetchone()[0]
    conn.close()
    return total if total else 0

# Find most sold product
def get_most_sold_product():
    conn = sqlite3.connect("inventory.db")
    cur = conn.cursor()
    cur.execute("""
        SELECT product_name, SUM(quantity_sold) as total_qty
        FROM sales
        GROUP BY product_name
        ORDER BY total_qty DESC
        LIMIT 1
    """)
    result = cur.fetchone()
    conn.close()
    return result if result else ("No sales yet", 0)


