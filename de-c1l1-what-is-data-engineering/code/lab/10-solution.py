# Lesson 1.1 LAB SOLUTION: the lesson pipeline, pointed at the lab file. Two checks added: unknown
# product_id and non-positive price. Extract from CSV, check rows, load to SQLite, ask one question.
import csv, sqlite3, sys, datetime, os
print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)

RAW = "lab/orders_lab.csv"
KNOWN_PRODUCTS = {"NOTE", "PEN", "BAG", "LAMP", "MOUSE"}
DB = "lab/run/lab.db"
REJECTS = "lab/run/lab_rejected.csv"

# 1. Extract
with open(RAW, newline="") as f:
    rows = list(csv.DictReader(f))
print("extract: rows read =", len(rows))

# 2. Transform: keep good rows, set bad rows aside with a reason
good, bad, seen = [], [], set()
for r in rows:
    reason = None
    if r["order_id"] in seen: reason = "duplicate order_id"
    elif not r["customer_id"]: reason = "missing customer_id"
    else:
        try:
            q = int(r["qty"]); p = float(r["unit_price"])
            datetime.date.fromisoformat(r["order_date"])
            if q <= 0: reason = "qty not positive"
            elif p <= 0: reason = "price not positive"
            elif r["product_id"] not in KNOWN_PRODUCTS: reason = "unknown product_id"
        except ValueError:
            reason = "bad number or date"
    if reason: bad.append({**r, "reason": reason})
    else:
        seen.add(r["order_id"]); good.append((int(r["order_id"]), r["customer_id"], r["product_id"],
            q, p, r["order_date"]))
print("transform: good =", len(good), "| rejected =", len(bad))
for b in bad: print("  rejected", b["order_id"], "->", b["reason"])
with open(REJECTS, "w", newline="") as f:
    w = csv.DictWriter(f,
        fieldnames=list(rows[0].keys()) + ["reason"]); w.writeheader(); w.writerows(bad)

# 3. Load
if os.path.exists(DB): os.remove(DB)
con = sqlite3.connect(DB)
con.execute("CREATE TABLE orders(order_id INTEGER PRIMARY KEY, customer_id TEXT, product_id TEXT, "
    "qty INTEGER, unit_price REAL, order_date TEXT)")
con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?)", good)
con.commit()
print("load: rows in table =", con.execute("SELECT COUNT(*) FROM orders").fetchone()[0])

# 4. Serve: the manager's question
print("report: revenue by product")
for pid, n, rev in con.execute("SELECT product_id, COUNT(*), ROUND(SUM(qty*unit_price),2) FROM "
    "orders GROUP BY product_id ORDER BY 3 DESC"):
    print(" ", pid, n, "orders", rev)
print("check: rows read", len(rows), "= good", len(good), "+ rejected", len(bad), "->",
    len(rows) == len(good) + len(bad))
