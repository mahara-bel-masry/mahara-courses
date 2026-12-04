# Lesson 1.4 ETL: Extract and Transform in Python, then Load only clean rows into DuckDB.
import csv, datetime, duckdb, os
from common import versions
versions()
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
    if reason: bad.append((line, int(r["order_id"]), reason))
    else:
        seen.add(r["order_id"])
        good.append((line, int(r["order_id"]), r["customer_id"], r["product_id"], q, p, d))
if os.path.exists("run/etl.duckdb"): os.remove("run/etl.duckdb")
con = duckdb.connect("run/etl.duckdb")
con.execute("CREATE TABLE orders (src_line INTEGER, order_id INTEGER, customer_id VARCHAR, product_id VARCHAR, "
            "qty INTEGER, unit_price DOUBLE, order_date DATE)")
con.execute("CREATE TABLE rejects (src_line INTEGER, order_id INTEGER, reason VARCHAR)")
con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?,?)", good)
con.executemany("INSERT INTO rejects VALUES (?,?,?)", bad)
con.close()
print("etl: read", len(rows), "rows | loaded", len(good), "| rejected", len(bad))
