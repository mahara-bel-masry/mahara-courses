# Lesson 1.2: test three simple predictors on two weeks the model has not seen; then train on the
# careless table.
import sqlite3, statistics
from common import *
versions()
def weekly(db):
    con = sqlite3.connect(db)
    return con.execute("SELECT strftime('%W', order_date), ROUND(SUM(qty*unit_price),2) FROM orders "
        "GROUP BY 1 ORDER BY 1").fetchall()
def methods(y):
    x = list(range(len(y)))
    sl, ic = statistics.linear_regression(x, y)
    return {"mean of earlier weeks": statistics.mean(y), "last week repeated": y[-1],
        "straight-line trend": sl * len(y) + ic}
clean = [r for r in weekly("run/clean.db") if r[0] != "43"]
print("weeks used (week 43 dropped, one day only):", clean)
for target in (2, 3):
    train = [r[1] for r in clean[:target]]; actual = clean[target][1]
    print("predict week", clean[target][0], "from", len(train), "weeks | actual", actual)
    for name, val in methods(train).items(): print("   ", name, "->", round(val, 2), "| error",
        round(val - actual, 2))
dirty = weekly("run/careless.db")
print("careless table weekly (note the None week):", dirty)
y = [r[1] for r in dirty if r[0] is not None and r[0] != "43"]
print("straight-line trend next week, careless table (None and 43 dropped) =",
    round(methods(y)["straight-line trend"],
        2), "| clean table =", round(methods([r[1] for r in clean])["straight-line trend"], 2))
