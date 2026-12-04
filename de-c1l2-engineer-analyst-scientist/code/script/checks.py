# Lesson 1.2 lab solution: five engineer checks, run against the clean table and the careless table.
import sqlite3
from common import *
versions()
raw_count = len(read_raw()); good, bad = split_rows(read_raw())
def run(db, rejected):
    con = sqlite3.connect(db); out = {}
    n = con.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
    out["rows read = loaded + rejected"] = (raw_count == n + rejected,
        f"{raw_count} vs {n}+{rejected}")
    b = con.execute("SELECT COUNT(*) FROM orders WHERE customer_id IS NULL OR customer_id = ''").fetchone()[0]
    out["no blank customer"] = (b == 0, f"blank {b}")
    q = con.execute("SELECT COUNT(*) FROM orders WHERE qty <= 0").fetchone()[0]
    out["no qty <= 0"] = (q == 0, f"bad {q}")
    u = n - con.execute("SELECT COUNT(DISTINCT order_id) FROM orders").fetchone()[0]
    out["order ids unique"] = (u == 0, f"repeated {u}")
    t = con.execute("SELECT SUM(qty*unit_price) FROM orders").fetchone()[0]
    s = sum(r[1] for r in con.execute("SELECT product_id, SUM(qty*unit_price) FROM orders GROUP BY 1"))
    out["sum by product = total"] = (round(t, 2) == round(s, 2), f"{round(t,2)} vs {round(s,2)}")
    d = con.execute("SELECT COUNT(*) FROM orders WHERE strftime('%Y-%m-%d', order_date) IS NULL").fetchone()[0]
    out["every date is a real date"] = (d == 0, f"bad {d}")
    return out
for name, db, rej in [("clean", "run/clean.db", len(bad)), ("careless", "run/careless.db", 0)]:
    print("table:", name)
    res = run(db, rej)
    for k, (ok, note) in res.items(): print("  ", "PASS" if ok else "FAIL", "|", k, "|", note)
    print("  verdict:",
        "all pass" if all(v[0] for v in res.values()) else "stop, do not hand this table over")
