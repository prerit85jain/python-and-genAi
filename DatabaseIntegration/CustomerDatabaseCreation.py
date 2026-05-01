import sqlite3

conn = sqlite3.connect("retail.db")
cursor = conn.cursor()

# Create customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT
)
""")

conn.commit()
print("Customers table created successfully.")
conn.close()
