# Lesson 1.2: what each job actually hands to the next person: three small files.
import sqlite3, statistics
from common import *
versions()
con = sqlite3.connect("run/clean.db"); raw = read_raw(); good, bad = split_rows(raw)
with open("run/handoff_engineer.md", "w") as f:
    f.write("# Handoff from the data engineer\n")
    f.write(f"table: run/clean.db, rows {len(good)}, read {len(raw)}, rejected {len(bad)}\n")
    for oid, why in bad: f.write(f"- rejected {oid}: {why}\n")
weeks = con.execute("SELECT strftime('%W', order_date), COUNT(*), ROUND(SUM(qty*unit_price),2) FROM "
    "orders GROUP BY 1 ORDER BY 1").fetchall()
top = con.execute("SELECT product_id, ROUND(SUM(qty*unit_price),2) FROM orders GROUP BY 1 ORDER BY "
    "2 DESC LIMIT 1").fetchone()
with open("run/handoff_analyst.md", "w") as f:
    f.write("# Handoff from the data analyst\n")
    f.write(f"top product: {top[0]} with {top[1]}\n")
    for w, n, r in weeks: f.write(f"- week {w}: {n} orders, revenue {r}\n")
    f.write("note: week 43 holds one day only\n")
y = [w[2] for w in weeks[1:]]; sl, ic = statistics.linear_regression(range(len(y)), y)
with open("run/handoff_scientist.md", "w") as f:
    f.write("# Handoff from the data scientist\n")
    f.write(f"straight-line prediction for the next week: {round(sl * len(y) + ic, 2)}\n")
    f.write(f"built from {len(y)} weeks of invented data; one test on a week it had not seen is not evidence\n")
for n in ["engineer", "analyst", "scientist"]:
    text = open(f"run/handoff_{n}.md").read()
    print("file run/handoff_" + n + ".md:", len(text.splitlines()), "lines")
    print(text)
