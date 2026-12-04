# Lesson 1.2 lab three solution: add a fourth predictor (mean of the last two weeks) and test all
# four on weeks 46 and 47.
import sqlite3, statistics
from common import *
versions()
con = sqlite3.connect("run/clean.db")
weeks = [r for r in con.execute("SELECT strftime('%W', order_date), ROUND(SUM(qty*unit_price),2) "
    "FROM orders GROUP BY 1 ORDER BY 1") if r[0] != "43"]
def preds(y):
    sl, ic = statistics.linear_regression(range(len(y)), y)
    return {"mean of all earlier weeks": statistics.mean(y), "last week repeated": y[-1],
        "mean of the last two weeks": statistics.mean(y[-2:]),
            "straight-line trend": sl * len(y) + ic}
score = {}
for t in (2, 3):
    train = [w[1] for w in weeks[:t]]; actual = weeks[t][1]
    print("week", weeks[t][0], "| actual", actual)
    for k, v in preds(train).items():
        score.setdefault(k, []).append(abs(v - actual)); print("   ", k, "->", round(v, 2),
            "| abs error", round(abs(v - actual), 2))
print("average absolute error over the two tests:")
for k, v in sorted(score.items(), key=lambda kv: statistics.mean(kv[1])): print("   ", k, "|",
    round(statistics.mean(v), 2))
