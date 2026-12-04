# Lesson 1.5: the size in bytes of each form, and proof that every form holds the same 200000 rows.
import csv, json, os, sqlite3, duckdb
from common import versions
versions()
F = "run/files/"
names = ["orders.csv", "orders.jsonl", "orders.sqlite", "orders.duckdb", "orders_plain.parquet",
         "orders_snappy.parquet", "orders_zstd.parquet"]
base = os.path.getsize(F + "orders.csv")
for n in names:
    b = os.path.getsize(F + n)
    print(f"{n:24s}{b:>12d} bytes | {b / base:5.2f} x the csv")
con = duckdb.connect()
tot = lambda q: con.execute(q).fetchone()
print("csv rows, revenue:", tot(f"SELECT COUNT(*), SUM(qty*unit_price) FROM read_csv('{F}orders.csv')"))
print("jsonl rows, revenue:", tot(f"SELECT COUNT(*), SUM(qty*unit_price) FROM read_json('{F}orders.jsonl')"))
s = sqlite3.connect(F + "orders.sqlite")
print("sqlite rows, revenue:", s.execute("SELECT COUNT(*), SUM(qty*unit_price) FROM orders").fetchone())
for n in ("plain", "snappy", "zstd"):
    print(f"parquet {n} rows, revenue:", tot(f"SELECT COUNT(*), SUM(qty*unit_price) FROM '{F}orders_{n}.parquet'"))
con.execute(f"ATTACH '{F}orders.duckdb' AS d (READ_ONLY)")
print("duckdb file rows, revenue:", tot("SELECT COUNT(*), SUM(qty*unit_price) FROM d.orders"))
