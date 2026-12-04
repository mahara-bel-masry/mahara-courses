# Lesson 1.2: a fair test for a predictor. Predict each day from the days before it, never from the
# future.
import sqlite3, statistics, datetime
from common import *
versions()
con = sqlite3.connect("run/clean.db")
by = dict(con.execute("SELECT order_date, SUM(qty*unit_price) FROM orders GROUP BY 1"))
days = [datetime.date(2026, 11, 1) + datetime.timedelta(n) for n in range(28)]
y = [by.get(d.isoformat(), 0.0) for d in days]
print("days =", len(y), "| days with no orders =", sum(1 for v in y if v == 0),
    "| mean daily revenue =", round(statistics.mean(y), 2))
errs = {"mean of the last 7 days": [], "yesterday repeated": [], "mean of all earlier days": []}
for i in range(14, 28):
    errs["mean of the last 7 days"].append(abs(statistics.mean(y[i-7:i]) - y[i]))
    errs["yesterday repeated"].append(abs(y[i-1] - y[i]))
    errs["mean of all earlier days"].append(abs(statistics.mean(y[:i]) - y[i]))
print("tested on", 28 - 14, "days (day 15 to day 28)")
for k, v in errs.items(): print(" ", k, "| average absolute error =", round(statistics.mean(v), 2))
print("average absolute distance of a day from the overall mean =",
    round(statistics.mean(abs(v - statistics.mean(y)) for v in y), 2))
