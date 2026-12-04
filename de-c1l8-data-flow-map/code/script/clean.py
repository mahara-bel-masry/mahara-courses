# Lesson 1.8, stage two: apply the rules; a row either goes to clean_orders or to rejects with one reason.
import sqlite3
from common import versions
from pipe import clean
versions()
con = sqlite3.connect("run/shop.db")
clean(con)
raw = con.execute("SELECT COUNT(*) FROM raw_orders").fetchone()[0]
ok = con.execute("SELECT COUNT(*) FROM clean_orders").fetchone()[0]
rej = con.execute("SELECT COUNT(*) FROM rejects").fetchone()[0]
print("raw rows:", raw, "| clean rows:", ok, "| rejected rows:", rej, "| clean + rejected equals raw:", ok + rej == raw)
print("rejects by reason:", con.execute("SELECT reason, COUNT(*) FROM rejects GROUP BY reason ORDER BY reason").fetchall())
print("first rejects (line_no, order_id, reason):")
for r in con.execute("SELECT * FROM rejects ORDER BY line_no LIMIT 4"): print(" ", r)
print("distinct order ids in clean_orders:", con.execute("SELECT COUNT(DISTINCT order_id) FROM clean_orders").fetchone()[0])
print("orders rejected for a reason other than duplicate:",
      con.execute("SELECT COUNT(DISTINCT order_id) FROM rejects WHERE reason <> 'duplicate'").fetchone()[0])
