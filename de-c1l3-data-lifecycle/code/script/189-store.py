# Lesson 1.3 stage two: store. Put everything in a raw table as TEXT, no cleaning, plus where it came from.
import sqlite3, json, csv, os
from common import versions
versions()
if os.path.exists("run/lifecycle.db"): os.remove("run/lifecycle.db")
con = sqlite3.connect("run/lifecycle.db")
con.execute("CREATE TABLE raw_csv (src_line INTEGER, order_id TEXT, customer_id TEXT, product_id TEXT, qty TEXT, "
    "unit_price TEXT, order_date TEXT)")
con.execute("CREATE TABLE raw_json (src_line INTEGER, body TEXT)")
for i, r in enumerate(csv.DictReader(open("run/landing/orders_raw.csv", newline="")), start=2):
    con.execute("INSERT INTO raw_csv VALUES (?,?,?,?,?,?,?)", (i, r["order_id"], r["customer_id"], r["product_id"],
        r["qty"], r["unit_price"], r["order_date"]))
for i, line in enumerate(open("run/landing/orders_app.jsonl"), start=1):
    con.execute("INSERT INTO raw_json VALUES (?,?)", (i, line.rstrip("\n")))
con.commit()
print("raw_csv rows:", con.execute("SELECT COUNT(*) FROM raw_csv").fetchone()[0])
print("raw_json rows:", con.execute("SELECT COUNT(*) FROM raw_json").fetchone()[0])
print("types stored in raw_csv.qty:", con.execute("SELECT DISTINCT typeof(qty) FROM raw_csv").fetchall())
print("a raw_json body:", con.execute("SELECT body FROM raw_json WHERE src_line = 2").fetchone()[0])
