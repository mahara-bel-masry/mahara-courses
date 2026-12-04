# Lesson 1.1 bug demo: the duplicate check is broken on purpose (seen.add is missing). What stops
# it?
import csv, sqlite3, sys
print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
rows = list(csv.DictReader(open("data/orders_raw.csv", newline="")))
good = []
for r in rows:
    if not r["customer_id"]: continue
    try: q = int(r["qty"]); p = float(r["unit_price"])
    except ValueError: continue
    if q <= 0: continue
    good.append((int(r["order_id"]), r["customer_id"], r["product_id"], q, p, r["order_date"]))
print("good rows =", len(good))
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE orders(order_id INTEGER PRIMARY KEY, customer_id TEXT, product_id TEXT, "
    "qty INTEGER, unit_price REAL, order_date TEXT)")
try:
    con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?)", good)
    con.commit()
except sqlite3.IntegrityError as e:
    print("load stopped:", type(e).__name__, "-", e)
print("rows in table after the failure =", con.execute("SELECT COUNT(*) FROM orders").fetchone()[0])
