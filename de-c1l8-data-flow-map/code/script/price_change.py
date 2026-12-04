# Lesson 1.8: change one price in a copy of the products file and see which served numbers move.
import sqlite3, shutil, os
from common import versions
from pipe import load_raw, clean, serve
versions()
def totals(folder):
    con = sqlite3.connect(":memory:"); load_raw(con, folder); clean(con); serve(con)
    return (con.execute("SELECT SUM(revenue) FROM daily_revenue").fetchone()[0],
            con.execute("SELECT status, COUNT(*) FROM payment_check GROUP BY status ORDER BY status").fetchall(),
            con.execute("SELECT SUM(units) FROM top_products").fetchone()[0])
shutil.rmtree("run/copy", ignore_errors=True); shutil.copytree("data", "run/copy")
a = totals("data")
t = open("run/copy/products.csv").read().replace("MUG,60", "MUG,65"); open("run/copy/products.csv", "w").write(t)
b = totals("run/copy")
print("original prices: revenue", a[0], "| units", a[2])
print("  payment_check:", a[1])
print("MUG price 60 -> 65: revenue", b[0], "| units", b[2])
print("  payment_check:", b[1])
print("revenue difference:", b[0] - a[0])
print("old orders were re-priced: the table keeps no price at order time")
shutil.rmtree("run/copy")
