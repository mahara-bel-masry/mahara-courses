# Lesson 1.8: run the whole pipeline twice from scratch and compare a fingerprint of every table.
import sqlite3, hashlib
from common import versions
from pipe import load_raw, clean, serve
versions()
def build():
    con = sqlite3.connect(":memory:"); load_raw(con, "data"); clean(con); serve(con); return con
def finger(con, t):
    rows = con.execute(f"SELECT * FROM {t} ORDER BY 1, 2").fetchall()
    return hashlib.sha256(repr(rows).encode()).hexdigest()[:12], len(rows)
a, b = build(), build()
TABLES = ["clean_orders", "rejects", "daily_revenue", "top_products", "payment_check"]
same = 0
for t in TABLES:
    fa, fb = finger(a, t), finger(b, t)
    same += fa == fb
    print(f"{t:14} run one {fa[0]} {fa[1]:5} rows | run two {fb[0]} {fb[1]:5} rows | same: {fa == fb}")
print("tables identical across two runs:", same, "of", len(TABLES))
