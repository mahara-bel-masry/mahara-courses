# Lesson 1.8: what payment_check does when one order is paid in two lines (the real run has none).
import sqlite3, shutil, json
from common import versions
from pipe import load_raw, clean, serve
versions()
shutil.rmtree("run/copy", ignore_errors=True); shutil.copytree("data", "run/copy")
lines = open("run/copy/payments.jsonl").read().splitlines()
first = json.loads(lines[0])      # order 1, paid 1005 in one line
lines[0] = json.dumps({"order_id": 1, "amount": 500})
lines.append(json.dumps({"order_id": 1, "amount": 505}))
open("run/copy/payments.jsonl", "w").write("\n".join(lines) + "\n")
con = sqlite3.connect(":memory:"); load_raw(con, "run/copy"); clean(con); serve(con)
print("order 1 was paid", first["amount"], "in one line; the copy splits it into 500 and 505")
print("payment_check rows now:", con.execute("SELECT COUNT(*) FROM payment_check").fetchone()[0], "(clean orders:", con.execute("SELECT COUNT(*) FROM clean_orders").fetchone()[0], ")")
print("rows for order 1:", con.execute("SELECT order_id, expected, paid, status FROM payment_check WHERE order_id = 1").fetchall())
print("reconcile-style check, payment_check rows equal clean orders:",
      con.execute("SELECT (SELECT COUNT(*) FROM payment_check) = (SELECT COUNT(*) FROM clean_orders)").fetchone()[0] == 1)
shutil.rmtree("run/copy")
