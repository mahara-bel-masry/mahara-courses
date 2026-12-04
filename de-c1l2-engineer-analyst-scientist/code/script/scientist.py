# Lesson 1.2, job three: the Data Scientist. Input = the clean table. Output = a prediction and how
# wrong it was on data it had not seen.
import sqlite3, statistics
from common import *
versions()
con = sqlite3.connect("run/clean.db")
rows = con.execute("SELECT strftime('%W', order_date), ROUND(SUM(qty*unit_price),2), COUNT(DISTINCT "
    "order_date) FROM orders GROUP BY 1 ORDER BY 1").fetchall()
print("week number | revenue | distinct days with orders")
for w, rev, d in rows: print(" ", w, rev, d)
def test(label, data):
    y = [r[1] for r in data]; x = list(range(len(y)))
    sl, ic = statistics.linear_regression(x[:-1], y[:-1]); pred = sl * x[-1] + ic
    naive = statistics.mean(y[:-1])
    print(label, "| weeks used:", len(y))
    print("  trained on", len(y) - 1, "| trend predicts last week =", round(pred, 2), "| actual =",
        y[-1], "| trend error =", round(pred - y[-1],
            2), "| naive average error =", round(naive - y[-1], 2))
    sl, ic = statistics.linear_regression(x, y)
    print("  trend trained on all weeks predicts the next week =", round(sl * len(y) + ic, 2))
test("all five weeks", rows)
test("without week 43 (it has orders on only one day)", rows[1:])
