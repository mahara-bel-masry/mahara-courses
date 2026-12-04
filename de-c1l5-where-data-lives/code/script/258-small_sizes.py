# Lesson 1.5: the same forms for the small file from lessons 1.1 to 1.4 (41 rows). Small files behave differently.
import os, json, csv, duckdb
from common import versions
versions()
os.makedirs("run/small", exist_ok=True)
con = duckdb.connect()
con.execute("CREATE TABLE o AS SELECT * FROM read_csv('data/orders_raw.csv', all_varchar=true)")
con.execute("COPY o TO 'run/small/o_snappy.parquet' (FORMAT parquet)")
con.execute("COPY o TO 'run/small/o_zstd.parquet' (FORMAT parquet, COMPRESSION zstd)")
rows = [dict(zip(r.keys(), r.values())) for r in csv.DictReader(open("data/orders_raw.csv", newline=""))]
with open("run/small/o.jsonl", "w") as f:
    for r in rows: f.write(json.dumps(r) + "\n")
for p in ("data/orders_raw.csv", "run/small/o.jsonl", "run/small/o_snappy.parquet", "run/small/o_zstd.parquet"):
    print(f"{p:30s}{os.path.getsize(p):>8d} bytes")
print("rows in each:", len(rows), con.execute("SELECT COUNT(*) FROM 'run/small/o_snappy.parquet'").fetchone()[0])
