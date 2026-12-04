# Lesson 1.1 LAB THREE SOLUTION: the batch is November 2026, so a date outside 2026-11-01 to
# 2026-11-30 is rejected with its own reason.
import csv, sqlite3, sys, datetime, os
print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
START, END = datetime.date(2026, 11, 1), datetime.date(2026, 11, 30)
RAW = "lab_three/orders_lab_three.csv"; DB = "lab_three/run/lab_three.db"
rows = list(csv.DictReader(open(RAW, newline="")))
print("extract: rows read =", len(rows))
good, bad = [], []
for r in rows:
    reason = None
    try:
        q = int(r["qty"]); p = float(r["unit_price"]); d = datetime.date.fromisoformat(r["order_date"])
        if q <= 0: reason = "qty not positive"
        elif d < START: reason = "date before the batch month"
        elif d > END: reason = "date after the batch month"
    except ValueError:
        reason = "bad number or date"
    if reason: bad.append((r["order_id"], reason, r["order_date"]))
    else: good.append((int(r["order_id"]), r["customer_id"], r["product_id"], q, p,
        r["order_date"]))
print("transform: good =", len(good), "| rejected =", len(bad))
for b in bad: print("  rejected", b[0], "->", b[1], "| date", repr(b[2]))
if os.path.exists(DB): os.remove(DB)
con = sqlite3.connect(DB)
con.execute("CREATE TABLE orders(order_id INTEGER PRIMARY KEY, customer_id TEXT, product_id TEXT, "
    "qty INTEGER, unit_price REAL, order_date TEXT)")
con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?)", good); con.commit()
print("load: rows in table =", len(good))
print("report: revenue by month")
for m, n, rev in con.execute("SELECT substr(order_date,1,7), COUNT(*), ROUND(SUM(qty*unit_price),2) "
    "FROM orders GROUP BY 1 ORDER BY 1"): print(" ", m, n, "orders", rev)
print("check: rows read", len(rows), "= good", len(good), "+ rejected", len(bad), "->",
    len(rows) == len(good) + len(bad))
