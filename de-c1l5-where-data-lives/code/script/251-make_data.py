# Lesson 1.5: build an invented dataset of 200000 orders and save it in six forms. Sizes come from sizes.py.
import csv, json, os, sqlite3, datetime, duckdb
from common import versions
versions()
N, PRODUCTS = 200000, [("BAG", 150.0), ("MOUSE", 250.0), ("LAMP", 180.0), ("NOTE", 35.0), ("PEN", 20.0)]
os.makedirs("run/files", exist_ok=True)
base = datetime.date(2026, 1, 1)
rows = []
for i in range(1, N + 1):
    p, price = PRODUCTS[(i * 7) % 5]
    cust = "C" + chr(65 + (i * 13) % 26) + chr(65 + (i * 5) % 26)
    rows.append((i, cust, p, 1 + (i * 3) % 4, price, (base + datetime.timedelta(days=(i * 11) % 330)).isoformat()))
head = ["order_id", "customer_id", "product_id", "qty", "unit_price", "order_date"]
with open("run/files/orders.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(head); w.writerows(rows)
with open("run/files/orders.jsonl", "w") as f:
    for r in rows: f.write(json.dumps(dict(zip(head, r))) + "\n")
if os.path.exists("run/files/orders.sqlite"): os.remove("run/files/orders.sqlite")
s = sqlite3.connect("run/files/orders.sqlite")
s.execute("CREATE TABLE orders (order_id INTEGER, customer_id TEXT, product_id TEXT, qty INTEGER, "
          "unit_price REAL, order_date TEXT)")
s.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?)", rows); s.commit(); s.close()
con = duckdb.connect()
con.execute("CREATE TABLE orders AS SELECT * FROM read_csv('run/files/orders.csv')")
for name, opt in (("snappy", "COMPRESSION snappy"), ("zstd", "COMPRESSION zstd"),
                  ("plain", "COMPRESSION uncompressed")):
    con.execute(f"COPY orders TO 'run/files/orders_{name}.parquet' (FORMAT parquet, {opt})")
if os.path.exists("run/files/orders.duckdb"): os.remove("run/files/orders.duckdb")
con.execute("ATTACH 'run/files/orders.duckdb' AS d"); con.execute("CREATE TABLE d.orders AS SELECT * FROM orders")
con.close()
print("rows written:", N, "| files:", sorted(os.listdir("run/files")))
