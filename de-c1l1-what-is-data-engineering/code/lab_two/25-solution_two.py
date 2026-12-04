# Lesson 1.1 LAB TWO SOLUTION: clean first (strip spaces, upper-case the product), then check. Bad
# date format is still rejected.
import csv, sqlite3, sys, datetime, os
print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
RAW = "lab_two/orders_lab_two.csv"; DB = "lab_two/run/lab_two.db"
KNOWN_PRODUCTS = {"NOTE", "PEN", "BAG", "LAMP", "MOUSE"}
rows = list(csv.DictReader(open(RAW, newline="")))
print("extract: rows read =", len(rows))
good, bad = [], []
for r in rows:
    reason = None
    r = {k: v.strip() for k, v in r.items()}
    r["product_id"] = r["product_id"].upper()
    try:
        q = int(r["qty"]); p = float(r["unit_price"]); datetime.date.fromisoformat(r["order_date"])
        if not r["customer_id"]: reason = "missing customer_id"
        elif q <= 0: reason = "qty not positive"
        elif p <= 0: reason = "price not positive"
        elif r["product_id"] not in KNOWN_PRODUCTS: reason = "unknown product_id"
    except ValueError:
        reason = "bad number or date"
    if reason: bad.append((r["order_id"], reason, r["customer_id"], r["product_id"],
        r["order_date"]))
    else: good.append((int(r["order_id"]), r["customer_id"], r["product_id"], q, p,
        r["order_date"]))
print("transform: good =", len(good), "| rejected =", len(bad))
for b in bad: print("  rejected", b[0], "->", b[1], "| customer", repr(b[2]), "| product",
    repr(b[3]), "| date", repr(b[4]))
if os.path.exists(DB): os.remove(DB)
con = sqlite3.connect(DB)
con.execute("CREATE TABLE orders(order_id INTEGER PRIMARY KEY, customer_id TEXT, product_id TEXT, "
    "qty INTEGER, unit_price REAL, order_date TEXT)")
con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?)", good); con.commit()
print("load: rows in table =", len(good))
print("customers in table:", sorted({r[0] for r in con.execute("SELECT customer_id FROM orders")}))
print("report: revenue by product")
for pid, n, rev in con.execute("SELECT product_id, COUNT(*), ROUND(SUM(qty*unit_price),2) FROM "
    "orders GROUP BY product_id ORDER BY 3 DESC"): print(" ", pid, n, "orders", rev)
print("check: rows read", len(rows), "= good", len(good), "+ rejected", len(bad), "->",
    len(rows) == len(good) + len(bad))
