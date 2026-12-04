# Lesson 1.4: what breaks. An invented file: 25000 good rows, then one row with qty "two" at the end.
import csv, duckdb
from common import versions
versions()
with open("run/late_bad.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["order_id", "qty"])
    for i in range(1, 25001): w.writerow([i, 1])
    w.writerow([25001, "two"])
print("invented file rows:", sum(1 for _ in open("run/late_bad.csv")) - 1)
con = duckdb.connect()
print("duckdb default, COUNT(*):", con.execute("SELECT COUNT(*) FROM read_csv('run/late_bad.csv')").fetchone()[0],
      "| qty type:", con.execute("DESCRIBE SELECT * FROM read_csv('run/late_bad.csv')").fetchall()[1][1])
try:
    con.execute("SELECT MAX(qty) FROM read_csv('run/late_bad.csv')").fetchone()
except duckdb.Error as e:
    print("duckdb default, MAX(qty) raises:", type(e).__name__, "|", str(e).splitlines()[0])
    print("  ", str(e).splitlines()[2])
print("duckdb all_varchar rows:",
    con.execute("SELECT COUNT(*) FROM read_csv('run/late_bad.csv', all_varchar=true)").fetchone()[0],
      "| bad qty after TRY_CAST:",
          con.execute("SELECT order_id, qty FROM read_csv('run/late_bad.csv', all_varchar=true) "
      "WHERE TRY_CAST(qty AS INTEGER) IS NULL").fetchall())
loaded = []
try:
    for r in csv.DictReader(open("run/late_bad.csv")): loaded.append(int(r["qty"]))
except ValueError as e:
    print("python int() without a check raises after", len(loaded), "rows:", e)
print("rows kept in the list when it died:", len(loaded), "(a load step after the loop never ran)")
