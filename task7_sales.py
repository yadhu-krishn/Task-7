import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1) Connect to SQLite (creates file if it doesn't exist)
conn = sqlite3.connect("sales_data.db")
cur = conn.cursor()

# 2) Create a simple sales table
cur.execute("""
CREATE TABLE IF NOT EXISTS sales (
    product TEXT,
    quantity INTEGER,
    price REAL
)
""")

# 3) Insert sample rows (edit or add more if you like)
rows = [
    ("Shirt", 10, 15.0),
    ("Shirt", 5, 15.0),
    ("Pants", 8, 25.0),
    ("Shoes", 3, 50.0),
    ("Shoes", 2, 50.0)
]
cur.executemany("INSERT INTO sales VALUES (?, ?, ?)", rows)
conn.commit()

# 4) Run a basic SQL summary query
query = """
SELECT 
    product,
    SUM(quantity) AS total_qty,
    SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC
"""
df = pd.read_sql_query(query, conn)

# 5) Print the result
print("Sales Summary:")
print(df)

# 6) Plot a simple bar chart for revenue
plt.figure(figsize=(6,4))
plt.bar(df["product"], df["revenue"])
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.title("Revenue by Product")
plt.tight_layout()
plt.savefig("sales_chart.png")  # saved image for your repo
plt.show()

# 7) Close DB connection
conn.close()

