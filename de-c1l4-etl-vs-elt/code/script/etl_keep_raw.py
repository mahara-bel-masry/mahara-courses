# Lesson 1.4: ETL again, but rejects also keeps the raw text of the row. Then ask the new_question again.
import csv, datetime, duckdb, os
from common import versions
versions()
lines = open("data/orders_raw.csv").read().split("\n")
rows = list(csv.DictReader(open("data/orders_raw.csv", newline="")))
good, bad, seen = [], [], set()
for line, r in enumerate(rows, start=2):
    reason = None
    if r["order_id"] in seen: reason = "duplicate order_id"
    elif not r["customer_id"]: reason = "missing customer_id"
    else:
        try:
            q = int(r["qty"]); p = float(r["unit_price"]); d = datetime.date.fromisoformat(r["order_date"])
            if q <= 0: reason = "qty not positive"
        except ValueError: reason = "bad number or date"
    if reason: bad.append((line, int(r["order_id"]), reason, lines[line - 1]))
    else:
        seen.add(r["order_id"])
        good.append((line, int(r["order_id"]), r["customer_id"], r["product_id"], q, p, d))
if os.path.exists("run/etl_raw.duckdb"): os.remove("run/etl_raw.duckdb")
con = duckdb.connect("run/etl_raw.duckdb")
con.execute("CREATE TABLE orders (src_line INTEGER, order_id INTEGER, customer_id VARCHAR, product_id VARCHAR, "
            "qty INTEGER, unit_price DOUBLE, order_date DATE)")
con.execute("CREATE TABLE rejects (src_line INTEGER, order_id INTEGER, reason VARCHAR, raw_line VARCHAR)")
con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?,?)", good)
con.executemany("INSERT INTO rejects VALUES (?,?,?,?)", bad)
print("etl_keep_raw: loaded", len(good), "| rejected", len(bad))
os.rename("data/orders_raw.csv", "data/orders_raw.hidden")
try:
    print("file hidden, rejects with raw text:")
    for r in con.execute("SELECT * FROM rejects ORDER BY src_line").fetchall(): print(" ", r)
finally:
    os.rename("data/orders_raw.hidden", "data/orders_raw.csv")
print("file restored:", os.path.exists("data/orders_raw.csv"))
