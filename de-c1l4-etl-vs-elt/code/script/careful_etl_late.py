# Lesson 1.4: the careful ETL (try/except around the conversion) on the invented late_bad.csv (run break_demo first).
import csv
from common import versions
versions()
good, bad = [], []
for line, r in enumerate(csv.DictReader(open("run/late_bad.csv")), start=2):
    try:
        good.append((line, int(r["order_id"]), int(r["qty"])))
    except ValueError:
        bad.append((line, r["order_id"], r["qty"], "bad number"))
print("careful etl: good", len(good), "| bad", bad)
