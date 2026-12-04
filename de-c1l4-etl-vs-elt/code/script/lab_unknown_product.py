# Lesson 1.4 lab: one new rule, "product_id must be one of BAG, MOUSE, LAMP, NOTE, PEN", written both ways.
# Invented file with 6 rows, one has product XYZ. The rule is the only thing checked here.
import csv, duckdb
from common import versions
versions()
rows = [["order_id", "product_id"], [1, "BAG"], [2, "XYZ"], [3, "PEN"], [4, "LAMP"], [5, "xyz"], [6, "NOTE"]]
csv.writer(open("run/lab_products.csv", "w", newline="")).writerows(rows)
KNOWN = {"BAG", "MOUSE", "LAMP", "NOTE", "PEN"}
data = list(csv.DictReader(open("run/lab_products.csv")))
etl_ok = [r["order_id"] for r in data if r["product_id"] in KNOWN]
etl_bad = [r["order_id"] for r in data if r["product_id"] not in KNOWN]
print("etl: ok", etl_ok, "| rejected", etl_bad)
con = duckdb.connect()
con.execute("CREATE TABLE raw AS SELECT * FROM read_csv('run/lab_products.csv', all_varchar=true)")
IN = "('BAG','MOUSE','LAMP','NOTE','PEN')"
ask = lambda cond: [r[0] for r in con.execute(
    f"SELECT order_id FROM raw WHERE product_id {cond} {IN} ORDER BY CAST(order_id AS INTEGER)").fetchall()]
elt_ok, elt_bad = ask("IN"), ask("NOT IN")
print("elt: ok", elt_ok, "| rejected", elt_bad)
print("same answer:", etl_ok == elt_ok and etl_bad == elt_bad)
