# Lesson 1.2: what the analyst sees if nobody checked. Same file, no checks except "can it be
# converted", no key on the table.
import sqlite3, os
from common import *
versions()
rows = read_raw(); keep = []
for r in rows:
    try: keep.append((int(r["order_id"]), r["customer_id"], r["product_id"], int(r["qty"]),
        float(r["unit_price"]), r["order_date"]))
    except ValueError: pass
if os.path.exists("run/careless.db"): os.remove("run/careless.db")
con = sqlite3.connect("run/careless.db")
con.execute("CREATE TABLE orders(order_id INTEGER, customer_id TEXT, product_id TEXT, qty INTEGER, "
    "unit_price REAL, order_date TEXT)")
con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?)", keep); con.commit()
print("careless table rows:", len(keep), "of", len(rows), "read")
