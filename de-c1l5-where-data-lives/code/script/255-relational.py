# Lesson 1.5: relational tables in SQLite: keys and rules stop bad rows. A csv file has no such rules.
import sqlite3, os
from common import versions
versions()
if os.path.exists("run/shop.sqlite"): os.remove("run/shop.sqlite")
con = sqlite3.connect("run/shop.sqlite")
con.execute("PRAGMA foreign_keys = ON")
con.execute("CREATE TABLE customers (customer_id TEXT PRIMARY KEY, city TEXT NOT NULL)")
con.execute("CREATE TABLE orders (order_id INTEGER PRIMARY KEY, customer_id TEXT NOT NULL "
            "REFERENCES customers(customer_id), qty INTEGER CHECK (qty > 0))")
con.executemany("INSERT INTO customers VALUES (?,?)", [("CI", "Cairo"), ("CD", "Giza")])
con.execute("INSERT INTO orders VALUES (1001, 'CI', 4)")
tries = [("duplicate order_id", "INSERT INTO orders VALUES (1001, 'CD', 1)"),
         ("unknown customer", "INSERT INTO orders VALUES (1002, 'ZZ', 1)"),
         ("qty not positive", "INSERT INTO orders VALUES (1003, 'CI', -2)"),
         ("missing customer", "INSERT INTO orders VALUES (1004, NULL, 1)")]
for label, sql in tries:
    try:
        con.execute(sql); print(label, "-> accepted")
    except sqlite3.Error as e:
        print(label, "->", type(e).__name__, "|", e)
print("rows in orders now:", con.execute("SELECT COUNT(*) FROM orders").fetchone()[0])
print("join:", con.execute("SELECT o.order_id, c.city, o.qty FROM orders o JOIN customers c "
                           "USING (customer_id)").fetchall())
con.commit()
con2 = sqlite3.connect("run/shop.sqlite")
print("without the foreign_keys pragma, unknown customer:")
con2.execute("INSERT INTO orders VALUES (1002, 'ZZ', 1)")
print("  accepted, rows in orders now:", con2.execute("SELECT COUNT(*) FROM orders").fetchone()[0])
con2.rollback()
print("  after rollback:", con2.execute("SELECT COUNT(*) FROM orders").fetchone()[0])
