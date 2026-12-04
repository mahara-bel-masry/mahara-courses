# Lesson 1.8: extend the map with a fourth source (refunds, invented here), check the map, and compute net revenue.
import sqlite3, shutil, json
from common import versions
from pipe import load_raw, clean, serve
from flowdef import NODES, EDGES
versions()
shutil.rmtree("run/copy", ignore_errors=True); shutil.copytree("data", "run/copy")
refunds = [{"order_id": 3, "amount": 110}, {"order_id": 8, "amount": 20}, {"order_id": 250, "amount": 60}, {"order_id": 5000, "amount": 35}]
with open("run/copy/refunds.jsonl", "w") as f:
    for r in refunds: f.write(json.dumps(r) + "\n")
nodes = dict(NODES); nodes.update({"refunds.jsonl": "source", "raw_refunds": "raw table", "net_revenue": "served table"})
edges = EDGES + [("refunds.jsonl", "raw_refunds", "load_raw"), ("raw_refunds", "net_revenue", "serve"), ("daily_revenue", "net_revenue", "serve"), ("net_revenue", "owner", "read")]
print("map before: nodes", len(NODES), "edges", len(EDGES), "| map after: nodes", len(nodes), "edges", len(edges))
print("edges that point at an unknown node:", len([e for e in edges if e[0] not in nodes or e[1] not in nodes]))
con = sqlite3.connect(":memory:"); load_raw(con, "run/copy"); clean(con); serve(con)
con.execute("CREATE TABLE raw_refunds(order_id, amount)")
con.executemany("INSERT INTO raw_refunds VALUES (?, ?)", [(str(r["order_id"]), str(r["amount"])) for r in refunds])
print("refund lines:", con.execute("SELECT COUNT(*) FROM raw_refunds").fetchone()[0])
print("refunds that match a clean order:", con.execute("SELECT COUNT(*) FROM raw_refunds WHERE order_id IN (SELECT CAST(order_id AS TEXT) FROM clean_orders)").fetchone()[0])
print("refunds with no clean order (order, amount):", con.execute("SELECT order_id, amount FROM raw_refunds WHERE order_id NOT IN (SELECT CAST(order_id AS TEXT) FROM clean_orders) ORDER BY 1").fetchall())
ok = con.execute("SELECT SUM(CAST(amount AS INTEGER)) FROM raw_refunds WHERE order_id IN (SELECT CAST(order_id AS TEXT) FROM clean_orders)").fetchone()[0]
rev = con.execute("SELECT SUM(revenue) FROM daily_revenue").fetchone()[0]
print("revenue", rev, "- matched refunds", ok, "= net", rev - ok)
shutil.rmtree("run/copy")
