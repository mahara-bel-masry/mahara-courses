# Lesson 1.2: why a test on data the model already saw means nothing. A model that memorises scores
# zero error.
import sqlite3, statistics
from common import *
versions()
con = sqlite3.connect("run/clean.db")
y = [r[0] for r in con.execute("SELECT ROUND(SUM(qty*unit_price),2) FROM orders WHERE "
    "strftime('%W', order_date) != '43' GROUP BY strftime('%W', order_date) ORDER BY strftime('%W', order_date)")]
print("weekly revenue (week 43 dropped):", y)
memo = {i: v for i, v in enumerate(y)}
print("memorising model, tested on weeks it saw: errors =", [round(memo[i] - y[i],
    2) for i in range(len(y))])
sl, ic = statistics.linear_regression(range(len(y) - 1), y[:-1])
print("memorising model on the next week: it has no answer (week index", len(y), "not in memory)")
print("straight line, trained on the first", len(y) - 1,
    "weeks, tested on the same weeks: errors =", [round(sl * i + ic - y[i],
        2) for i in range(len(y) - 1)])
print("straight line on the week it did not see: error =", round(sl * (len(y) - 1) + ic - y[-1], 2))
