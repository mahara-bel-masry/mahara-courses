# Lesson 1.8, stage one: copy the three source files into raw tables, everything as text, with the line number.
import sqlite3, os
from common import versions
from pipe import load_raw
versions()
if os.path.exists("run/shop.db"): os.remove("run/shop.db")
con = sqlite3.connect("run/shop.db")
load_raw(con, "data")
for t in ("raw_orders", "raw_payments", "raw_products"):
    print(t, "rows:", con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0])
print("first raw order row:", con.execute("SELECT * FROM raw_orders ORDER BY line_no LIMIT 1").fetchone())
print("typeof qty in raw_orders:", con.execute("SELECT DISTINCT typeof(qty) FROM raw_orders").fetchall())
