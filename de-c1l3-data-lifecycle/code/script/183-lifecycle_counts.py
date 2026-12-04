# Lesson 1.3: every row that entered must be accounted for at the end of each stage.
import sqlite3
from common import versions
versions()
con = sqlite3.connect("run/lifecycle.db")
q = lambda s: con.execute(s).fetchone()[0]
csv_in = q("SELECT COUNT(*) FROM raw_csv")
csv_ok = q("SELECT COUNT(*) FROM lines WHERE source='csv'")
csv_bad = q("SELECT COUNT(*) FROM rejects WHERE source='csv'")
js_in = q("SELECT COUNT(*) FROM raw_json")
js_orders = q("SELECT COUNT(DISTINCT order_id) FROM lines WHERE source='json'")
js_bad = q("SELECT COUNT(*) FROM rejects WHERE source='json'")
print("csv: in", csv_in, "= kept", csv_ok, "+ rejected", csv_bad, "->", csv_in == csv_ok + csv_bad)
print("json: lines in", js_in, "= orders kept", js_orders, "+ rejected", js_bad, "->", js_in == js_orders + js_bad)
print("json order lines vs orders:", q("SELECT COUNT(*) FROM lines WHERE source='json'"), "lines from", js_orders,
    "orders (one order can have several items)")
print("served revenue equals sum of lines:", q("SELECT ROUND(SUM(qty*unit_price),2) FROM lines"))
