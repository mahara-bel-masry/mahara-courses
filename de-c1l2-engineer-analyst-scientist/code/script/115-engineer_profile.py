# Lesson 1.2: the engineer hands over the table with a profile, so the next person knows what is
# inside.
import sqlite3
from common import *
versions()
con = sqlite3.connect("run/clean.db")
print("rows =", con.execute("SELECT COUNT(*) FROM orders").fetchone()[0])
for col in ["order_id", "customer_id", "product_id", "qty", "unit_price", "order_date"]:
    nulls = con.execute(f"SELECT COUNT(*) FROM orders WHERE {col} IS NULL OR {col} = ''").fetchone()[0]
    dist, lo, hi = con.execute(f"SELECT COUNT(DISTINCT {col}), MIN({col}), MAX({col}) FROM orders").fetchone()
    print(f"column {col}: blank {nulls} | distinct {dist} | min {lo} | max {hi}")
print("column types as stored:", [(r[1], r[2]) for r in con.execute("PRAGMA table_info(orders)")])
print("primary key column:", [r[1] for r in con.execute("PRAGMA table_info(orders)") if r[5]])
