# Lesson 1.5: adding rows. A csv grows by appending a line. A Parquet file is not edited: we add a second file.
import csv, duckdb, os
from common import versions
versions()
con = duckdb.connect()
os.makedirs("run/app", exist_ok=True)
SRC = "run/files/orders_zstd.parquet"
con.execute(f"COPY (SELECT * FROM '{SRC}' LIMIT 1000) TO 'run/app/a.parquet' (FORMAT parquet)")
con.execute(f"COPY (SELECT * FROM '{SRC}' LIMIT 1000) TO 'run/app/a.csv' (HEADER)")
print("before: csv bytes", os.path.getsize("run/app/a.csv"),
      "| parquet bytes", os.path.getsize("run/app/a.parquet"))
print("line ending of the csv DuckDB wrote:", repr(open("run/app/a.csv", "rb").read()[-3:]))
new = [900001, "CX", "PEN", 1, 20.0, "2026-12-01"]
with open("run/app/a.csv", "a", newline="") as f: csv.writer(f).writerow(new)
print("after append with the default csv writer:", repr(open("run/app/a.csv", "rb").read()[-3:]))
try:
    n = con.execute("SELECT COUNT(*) FROM read_csv('run/app/a.csv')").fetchone()[0]
    print("csv rows:", n)
except duckdb.Error as e:
    m = str(e).splitlines()
    print("read_csv raises:", type(e).__name__, "|", m[0], m[1])
good = open("run/app/a.csv", "rb").read().decode()[:-len("900001,CX,PEN,1,20.0,2026-12-01\r\n")]
with open("run/app/c.csv", "w", newline="") as f: f.write(good)
with open("run/app/c.csv", "a", newline="") as f: csv.writer(f, lineterminator="\n").writerow(new)
n = con.execute("SELECT COUNT(*) FROM read_csv('run/app/c.csv')").fetchone()[0]
print("same append with lineterminator newline, rows:", n)
con.execute("COPY (SELECT 900001 AS order_id, 'CX' AS customer_id, 'PEN' AS product_id, 1::BIGINT AS qty, "
            "20.0::DOUBLE AS unit_price, DATE '2026-12-01' AS order_date) TO 'run/app/b.parquet' (FORMAT parquet)")
pq = [x for x in sorted(os.listdir("run/app")) if x.endswith(".parquet")]
print("parquet files:", pq, "| rows over both:",
      con.execute("SELECT COUNT(*) FROM read_parquet('run/app/*.parquet')").fetchone()[0])
print("a.parquet bytes unchanged:", os.path.getsize("run/app/a.parquet"))
