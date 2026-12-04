# Lesson 1.2: the analyst saw 10 Saturday orders. The engineer checks if that is a data problem.
import sqlite3, datetime, collections
from common import *
versions()
con = sqlite3.connect("run/clean.db")
rows = con.execute("SELECT order_date, order_id, product_id, qty*unit_price FROM orders ORDER BY "
    "order_date, order_id").fetchall()
sat = [r for r in rows if datetime.date.fromisoformat(r[0]).weekday() == 5]
print("Saturday orders in clean table:", len(sat))
per_day = collections.Counter(r[0] for r in sat)
for d, n in sorted(per_day.items()): print("  ", d, datetime.date.fromisoformat(d).strftime("%A"),
    n, "orders")
print("order ids on Saturdays:", [r[1] for r in sat])
print("distinct Saturdays in the month:", len(per_day), "| all Saturdays in November 2026:",
    [d.isoformat() for d in (datetime.date(2026, 11,
        1) + datetime.timedelta(n) for n in range(30)) if d.weekday() == 5])
raw = read_raw(); good, bad = split_rows(raw)
bad_ids = {b[0] for b in bad}; rej_sat = []
for r in raw:
    if r["order_id"] in bad_ids:
        try:
            if datetime.date.fromisoformat(r["order_date"]).weekday() == 5: rej_sat.append(r["order_id"])
        except ValueError: pass
print("rejected rows with a valid date that falls on a Saturday:", rej_sat)
print("duplicate order ids among Saturday orders:", len(sat) - len({r[1] for r in sat}))
