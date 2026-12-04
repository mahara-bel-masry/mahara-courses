# Lesson 1.3 lab: a second way to make a load safe to repeat. A unique key plus INSERT OR IGNORE, on a copy of the
# db.
import sqlite3, shutil
from common import versions
versions()
shutil.copyfile("run/lifecycle.db", "run/lifecycle_upsert.db")
con = sqlite3.connect("run/lifecycle_upsert.db")
q = lambda s: con.execute(s).fetchone()[0]
con.execute("CREATE TABLE lines_safe AS SELECT * FROM lines WHERE 0")
con.execute("CREATE UNIQUE INDEX one_line ON lines_safe(order_id, product_id)")
for n in (1, 2, 3):
    con.execute("INSERT OR IGNORE INTO lines_safe SELECT * FROM lines")
    con.commit()
    print("load", n, "-> lines_safe:", q("SELECT COUNT(*) FROM lines_safe"), "rows, revenue",
        q("SELECT ROUND(SUM(qty*unit_price),2) FROM lines_safe"))
print("lines (source):", q("SELECT COUNT(*) FROM lines"))
