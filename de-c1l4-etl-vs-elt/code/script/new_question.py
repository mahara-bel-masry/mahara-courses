# Lesson 1.4: a question asked after the load. "For every rejected row, what text did the file really have?"
import duckdb, csv
from common import versions
versions()
etl = duckdb.connect("run/etl.duckdb", read_only=True)
elt = duckdb.connect("run/elt.duckdb", read_only=True)
print("etl rejects columns:", [r[0] for r in etl.execute("DESCRIBE rejects").fetchall()], "| tables:",
    [r[0] for r in etl.execute("SHOW TABLES").fetchall()])
print("elt, one query inside the database:")
for r in elt.execute("SELECT r.src_line, r.reason, w.qty, w.unit_price, w.order_date FROM rejects r JOIN raw w "
    "USING (src_line) "
                     "ORDER BY r.src_line").fetchall():
    print(" ", r)
print("etl, the database cannot answer, so we reopen the csv by line number:")
lines = open("data/orders_raw.csv").read().split("\n")
for (ln, why) in etl.execute("SELECT src_line, reason FROM rejects ORDER BY src_line").fetchall():
    print(" ", (ln, why, lines[ln - 1]))
