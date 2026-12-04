# Lesson 1.5: a comma inside a value, an empty cell and a NULL: csv versus Parquet (invented rows).
import csv, duckdb, os
from common import versions
versions()
os.makedirs("run/nq", exist_ok=True)
rows = [(1, "Nile Basket, Cairo", 10.5), (2, "", 3.0), (3, None, None)]
with open("run/nq/t.csv", "w", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows([("id", "name", "price")] + rows)
print(open("run/nq/t.csv").read().splitlines())
con = duckdb.connect()
print("read_csv:", con.execute("SELECT * FROM read_csv('run/nq/t.csv')").fetchall())
print("name is NULL:", con.execute("SELECT id, name IS NULL FROM read_csv('run/nq/t.csv') ORDER BY id").fetchall())
con.execute("CREATE TABLE t (id BIGINT, name VARCHAR, price DOUBLE)")
con.executemany("INSERT INTO t VALUES (?,?,?)", rows)
con.execute("COPY t TO 'run/nq/t.parquet' (FORMAT parquet)")
print("parquet:", con.execute("SELECT * FROM 'run/nq/t.parquet' ORDER BY id").fetchall())
print("name is NULL:", con.execute("SELECT id, name IS NULL FROM 'run/nq/t.parquet' ORDER BY id").fetchall())
