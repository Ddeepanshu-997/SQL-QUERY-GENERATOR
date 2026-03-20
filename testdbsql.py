import sqlite3
import random
from datetime import datetime, timedelta

DB_NAME = "realistic_chatbot_test.db"

def create_connection():
    return sqlite3.connect(DB_NAME)

def create_tables(conn):
    cursor = conn.cursor()

    cursor.executescript("""
    PRAGMA foreign_keys = ON;

    CREATE TABLE customers (
        customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT,
        last_name TEXT,
        email TEXT UNIQUE,
        phone TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE addresses (
        address_id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        city TEXT,
        state TEXT,
        country TEXT,
        postal_code TEXT,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    );

    CREATE TABLE categories (
        category_id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_name TEXT
    );

    CREATE TABLE suppliers (
        supplier_id INTEGER PRIMARY KEY AUTOINCREMENT,
        supplier_name TEXT,
        contact_email TEXT
    );

    CREATE TABLE products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_name TEXT,
        category_id INTEGER,
        price REAL,
        stock_quantity INTEGER,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (category_id) REFERENCES categories(category_id)
    );

    CREATE TABLE product_suppliers (
        product_id INTEGER,
        supplier_id INTEGER,
        PRIMARY KEY (product_id, supplier_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id),
        FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
    );

    CREATE TABLE orders (
        order_id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        order_date DATETIME,
        status TEXT,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    );

    CREATE TABLE order_items (
        order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER,
        product_id INTEGER,
        quantity INTEGER,
        price REAL,
        FOREIGN KEY (order_id) REFERENCES orders(order_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    );

    CREATE TABLE payments (
        payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER,
        payment_date DATETIME,
        amount REAL,
        payment_method TEXT,
        FOREIGN KEY (order_id) REFERENCES orders(order_id)
    );

    CREATE TABLE shipments (
        shipment_id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER,
        shipped_date DATETIME,
        delivery_date DATETIME,
        carrier TEXT,
        FOREIGN KEY (order_id) REFERENCES orders(order_id)
    );

    CREATE TABLE reviews (
        review_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER,
        customer_id INTEGER,
        rating INTEGER,
        comment TEXT,
        review_date DATETIME,
        FOREIGN KEY (product_id) REFERENCES products(product_id),
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    );
    """)
    conn.commit()


def seed_data(conn):
    cursor = conn.cursor()

    # Categories
    categories = ["Electronics", "Clothing", "Books", "Home Appliances"]
    for cat in categories:
        cursor.execute("INSERT INTO categories (category_name) VALUES (?)", (cat,))

    # Suppliers
    for i in range(5):
        cursor.execute(
            "INSERT INTO suppliers (supplier_name, contact_email) VALUES (?, ?)",
            (f"Supplier_{i}", f"supplier{i}@mail.com")
        )

    # Customers
    for i in range(20):
        cursor.execute(
            "INSERT INTO customers (first_name, last_name, email, phone) VALUES (?, ?, ?, ?)",
            (f"First{i}", f"Last{i}", f"user{i}@mail.com", f"99999999{i}")
        )

    # Products
    for i in range(30):
        cursor.execute(
            "INSERT INTO products (product_name, category_id, price, stock_quantity) VALUES (?, ?, ?, ?)",
            (f"Product_{i}", random.randint(1, 4), random.uniform(10, 500), random.randint(10, 100))
        )

    # Orders + Order Items + Payments + Shipments
    for i in range(50):
        order_date = datetime.now() - timedelta(days=random.randint(1, 365))
        cursor.execute(
            "INSERT INTO orders (customer_id, order_date, status) VALUES (?, ?, ?)",
            (random.randint(1, 20), order_date, random.choice(["Pending", "Shipped", "Delivered"]))
        )
        order_id = cursor.lastrowid

        total_amount = 0
        for _ in range(random.randint(1, 5)):
            product_id = random.randint(1, 30)
            quantity = random.randint(1, 3)
            price = random.uniform(10, 500)
            total_amount += quantity * price

            cursor.execute(
                "INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (?, ?, ?, ?)",
                (order_id, product_id, quantity, price)
            )

        cursor.execute(
            "INSERT INTO payments (order_id, payment_date, amount, payment_method) VALUES (?, ?, ?, ?)",
            (order_id, datetime.now(), total_amount, random.choice(["Card", "UPI", "Cash"]))
        )

        cursor.execute(
            "INSERT INTO shipments (order_id, shipped_date, delivery_date, carrier) VALUES (?, ?, ?, ?)",
            (order_id, datetime.now(), datetime.now() + timedelta(days=5), random.choice(["FedEx", "DHL", "BlueDart"]))
        )

    conn.commit()


if __name__ == "__main__":
    conn = create_connection()
    create_tables(conn)
    seed_data(conn)
    conn.close()
    print("Database Created Successfully!")
