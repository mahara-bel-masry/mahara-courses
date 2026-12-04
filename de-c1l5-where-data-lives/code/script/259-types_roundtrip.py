# Lesson 1.5: what each form remembers about types. csv and jsonl are text; parquet and sqlite keep a schema.
import duckdb, sqlite3
from common import versions
versions()
con = duckdb.connect()
F = "run/files/"
def types(src): return [(r[0], r[1]) for r in con.execute(f"DESCRIBE SELECT * FROM {src}").fetchall()]
print("csv, read_csv alone:", types(f"'{F}orders.csv'"))
print("jsonl, read_json alone:", types(f"read_json('{F}orders.jsonl')"))
print("parquet:", types(f"'{F}orders_zstd.parquet'"))
s = sqlite3.connect(F + "orders.sqlite")
print("sqlite declared:", [(r[1], r[2]) for r in s.execute("PRAGMA table_info(orders)").fetchall()])
print("sqlite order_date typeof:", s.execute("SELECT typeof(order_date) FROM orders LIMIT 1").fetchone()[0])
