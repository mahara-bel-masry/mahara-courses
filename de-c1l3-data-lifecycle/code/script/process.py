# Lesson 1.3 stage three: process. One clean orders_lines table from both sources, rejects with reasons and source
# line.
import sqlite3, json, datetime
from common import versions
versions()
con = sqlite3.connect("run/lifecycle.db")
con.execute("DROP TABLE IF EXISTS lines"); con.execute("DROP TABLE IF EXISTS rejects")
con.execute("CREATE TABLE lines (source TEXT, order_id INTEGER, customer_id TEXT, product_id TEXT, qty INTEGER, "
    "unit_price REAL, order_date TEXT)")
con.execute("CREATE TABLE rejects (source TEXT, src_line INTEGER, reason TEXT)")
seen = set()
def check(oid, cust, prod, qty, price, day):
    if oid in seen: return "duplicate order_id"
    if not cust: return "missing customer_id"
    try:
        q = int(qty); p = float(price); datetime.date.fromisoformat(day)
    except (ValueError, TypeError): return "bad number or date"
    if q <= 0: return "qty not positive"
    return None
for ln, oid, cust, prod, qty, price, day in con.execute("SELECT * FROM raw_csv ORDER BY src_line").fetchall():
    why = check(oid, cust, prod, qty, price, day)
    if why: con.execute("INSERT INTO rejects VALUES ('csv',?,?)", (ln, why)); continue
    seen.add(oid)
    con.execute("INSERT INTO lines VALUES ('csv',?,?,?,?,?,?)", (int(oid), cust, prod, int(qty), float(price),
        day))
for ln, body in con.execute("SELECT * FROM raw_json ORDER BY src_line").fetchall():
    try: d = json.loads(body)
    except json.JSONDecodeError as e:
        con.execute("INSERT INTO rejects VALUES ('json',?,?)", (ln, "not valid json: " + e.msg)); continue
    oid = str(d["order_id"])
    if not d["items"]:
        con.execute("INSERT INTO rejects VALUES ('json',?,?)", (ln, "order with no items"))
        continue
    bad = None; rows = []
    for it in d["items"]:
        bad = check("x" + oid + it["product_id"], d["customer_id"], it["product_id"], it["qty"], it["unit_price"],
            d["order_date"])
        if bad: break
        rows.append(it)
    if bad: con.execute("INSERT INTO rejects VALUES ('json',?,?)", (ln, bad)); continue
    if oid in seen: con.execute("INSERT INTO rejects VALUES ('json',?,?)", (ln, "duplicate order_id")); continue
    seen.add(oid)
    for it in rows: con.execute("INSERT INTO lines VALUES ('json',?,?,?,?,?,?)", (d["order_id"], d["customer_id"],
        it["product_id"], it["qty"], it["unit_price"], d["order_date"]))
con.commit()
for s in ("csv", "json"):
    print(s, "lines:", con.execute("SELECT COUNT(*) FROM lines WHERE source=?", (s,)).fetchone()[0], "| rejects:",
        con.execute("SELECT COUNT(*) FROM rejects WHERE source=?", (s,)).fetchone()[0])
for r in con.execute("SELECT source, src_line, reason FROM rejects ORDER BY source, src_line"): print("  reject",
    r)
print("json orders kept:",
    con.execute("SELECT COUNT(DISTINCT order_id) FROM lines WHERE source='json'").fetchone()[0],
        "| json lines for order 2001:",
            con.execute("SELECT COUNT(*) FROM lines WHERE order_id=2001").fetchone()[0])
