# Lesson 1.3: what happens if a stage appends instead of rebuilding. Works on a copy, the real db is not touched.
import sqlite3, shutil
from common import versions
versions()
shutil.copyfile("run/lifecycle.db", "run/lifecycle_copy.db")
con = sqlite3.connect("run/lifecycle_copy.db")
q = lambda s: con.execute(s).fetchone()[0]
print("before:", q("SELECT COUNT(*) FROM raw_csv"), "raw csv rows,",
    q("SELECT ROUND(SUM(qty*unit_price),2) FROM lines"), "revenue")
con.execute("INSERT INTO raw_csv SELECT * FROM raw_csv")
con.execute("INSERT INTO lines SELECT * FROM lines")
con.commit()
print("after a naive second load:", q("SELECT COUNT(*) FROM raw_csv"), "raw csv rows,",
    q("SELECT ROUND(SUM(qty*unit_price),2) FROM lines"), "revenue")
print("distinct order_id in lines:", q("SELECT COUNT(DISTINCT order_id) FROM lines"), "| lines:",
    q("SELECT COUNT(*) FROM lines"))
