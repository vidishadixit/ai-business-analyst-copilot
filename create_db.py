import sqlite3

conn = sqlite3.connect("sales.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER,
    region TEXT,
    product TEXT,
    sales_amount REAL
)
""")

cursor.execute("""
INSERT INTO sales VALUES
(1, 'West', 'Laptop', 5000),
(2, 'East', 'Phone', 3000),
(3, 'West', 'Tablet', 2000),
(4, 'North', 'Laptop', 4500)
""")

conn.commit()

conn.close()

print("Database created successfully!")