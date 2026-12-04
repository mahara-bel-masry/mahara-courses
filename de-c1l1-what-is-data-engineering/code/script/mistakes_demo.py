# Lesson 1.1 mistakes demo: three wrong ways, run on purpose so the numbers are real.
import csv, sqlite3, sys, datetime
print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
rows = list(csv.DictReader(open("data/orders_raw.csv", newline="")))

# Mistake 1: skip bad rows silently, no row-count check
print("--- mistake 1: silent skip")
kept = []
for r in rows:
    try:
        q = int(r["qty"]); p = float(r["unit_price"]); datetime.date.fromisoformat(r["order_date"])
        kept.append((r["order_id"], r["customer_id"], r["product_id"], q, p))
    except ValueError:
        pass
print("rows read", len(rows), "| rows kept", len(kept), "| no reason printed for anything lost")
print("rows kept include missing customer:", sum(1 for k in kept if not k[1]), "| negative qty:",
    sum(1 for k in kept if k[3] <= 0), "| duplicate ids:", len(kept) - len({k[0] for k in kept}))

# Mistake 2: load twice into a table with no key
print("--- mistake 2: rerun loads again")
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE orders(order_id INTEGER, product_id TEXT, qty INTEGER, unit_price REAL)")
good = [(int(r["order_id"]), r["product_id"], int(r["qty"]),
    float(r["unit_price"])) for r in rows if r["order_id"] not in ("1007","1014","1021","1031") and r["customer_id"]]
seen = set(); uniq = []
for g in good:
    if g[0] not in seen: seen.add(g[0]); uniq.append(g)
for run in (1, 2):
    con.executemany("INSERT INTO orders VALUES (?,?,?,?)", uniq)
    n, rev = con.execute("SELECT COUNT(*), SUM(qty*unit_price) FROM orders WHERE product_id='BAG'").fetchone()
    print("after run", run, "| rows in table",
        con.execute("SELECT COUNT(*) FROM orders").fetchone()[0], "| BAG rows", n, "| BAG revenue", rev)

# Mistake 3: leave numbers as text
print("--- mistake 3: numbers left as text")
qs = ["9", "10", "100"]
print("sorted as text:", sorted(qs), "| sorted as numbers:", sorted(qs, key=int))
print("text plus text:", "1" + "1", "| number plus number:", int("1") + int("1"))
