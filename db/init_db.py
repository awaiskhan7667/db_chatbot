import sqlite3
from datetime import date

# Connect to SQLite database
conn = sqlite3.connect("db/database.db")
cursor = conn.cursor()

# Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    created_at DATE
)
""")

# Create orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    product TEXT,
    amount REAL,
    order_date DATE,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")

# Insert sample users
users = [
    ("Ali Khan", "ali@gmail.com", date(2024, 1, 10)),
    ("Awais Khan", "awais@gmail.com", date(2024, 2, 5)),
    ("Sara Ahmed", "sara@gmail.com", date(2024, 3, 15))
]

cursor.executemany(
    "INSERT INTO users (name, email, created_at) VALUES (?, ?, ?)",
    users
)

# Insert sample orders
orders = [
    (1, "Laptop", 1200.50, date(2024, 4, 1)),
    (2, "Mobile", 500.00, date(2024, 4, 3)),
    (1, "Headphones", 150.75, date(2024, 4, 10)),
    (3, "Tablet", 800.00, date(2024, 4, 15))
]

cursor.executemany(
    "INSERT INTO orders (user_id, product, amount, order_date) VALUES (?, ?, ?, ?)",
    orders
)

conn.commit()
conn.close()

print("✅ Database initialized with sample data")
