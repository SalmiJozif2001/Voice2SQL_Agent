import sqlite3

conn = sqlite3.connect("test_db.db")
c = conn.cursor()

c.execute("CREATE TABLE IF NOT EXISTS sales (id INTEGER PRIMARY KEY, item TEXT, amount INTEGER, date TEXT)")
c.execute("INSERT INTO sales (item, amount, date) VALUES ('Laptop', 1200, '2023-01-01')")
c.execute("INSERT INTO sales (item, amount, date) VALUES ('Mouse', 20, '2023-01-02')")

conn.commit()
conn.close()
print("✅ Database created: dummy_sales.db")