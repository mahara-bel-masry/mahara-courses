# Lesson 1.2, job one: the Data Engineer. Output = a trusted table plus a rejects list plus a check.
import sqlite3, os
from common import *
versions()
rows = read_raw(); good, bad = split_rows(rows)
os.makedirs("run", exist_ok=True)
if os.path.exists("run/clean.db"): os.remove("run/clean.db")
con = sqlite3.connect("run/clean.db")
con.execute("CREATE TABLE orders(order_id INTEGER PRIMARY KEY, customer_id TEXT, product_id TEXT, "
    "qty INTEGER, unit_price REAL, order_date TEXT)")
con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?)", good); con.commit()
print("engineer output 1: table run/clean.db with",
    con.execute("SELECT COUNT(*) FROM orders").fetchone()[0], "rows")
print("engineer output 2: rejects list", [b for b in bad])
print("engineer output 3: check read", len(rows), "= good", len(good), "+ rejected", len(bad), "->",
    len(rows) == len(good) + len(bad))
