# Lesson 1.8: invent three source files for a made-up online store, with defects planted on a fixed pattern.
import csv, json, os
from common import versions
versions()
os.makedirs("data", exist_ok=True)
PRODUCTS = [("BAG", 150), ("MOUSE", 250), ("LAMP", 180), ("NOTE", 35), ("PEN", 20), ("MUG", 60)]
with open("data/products.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["product_id", "price"]); w.writerows(PRODUCTS)
N = 2000
rows = []
for i in range(1, N + 1):
    p = PRODUCTS[(i * 7) % 6][0]
    qty = str(1 + (i * 3) % 4)
    day = f"2026-11-{1 + (i * 11) % 28:02d}"
    cust = f"C{(i * 37) % 300:03d}"
    if i % 333 == 0: p = "XYZ"              # a product that is not in the catalog
    if i % 400 == 0: qty = "two"            # a quantity written as a word
    if i % 500 == 0: day = "31/11/2026"     # a date that does not exist
    rows.append([i, cust, p, qty, day])
    if i % 250 == 0: rows.append([i, cust, p, qty, day])   # the same row sent twice
with open("data/web_orders.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["order_id", "customer_id", "product_id", "qty", "order_date"]); w.writerows(rows)
price = dict(PRODUCTS)
pays = 0
with open("data/payments.jsonl", "w") as f:
    for i in range(1, N + 1):
        if i % 50 == 0: continue              # an order with no payment
        p = PRODUCTS[(i * 7) % 6][0]; q = 1 + (i * 3) % 4
        amount = q * price[p] + (5 if i % 200 == 1 else 0)   # a few payments are 5 more than the order
        f.write(json.dumps({"order_id": i, "amount": amount}) + "\n"); pays += 1
print("web_orders.csv rows:", len(rows), "| distinct order ids:", len({r[0] for r in rows}))
print("payments.jsonl rows:", pays, "| products.csv rows:", len(PRODUCTS))
print("planted: duplicates", N // 250, "| unknown product", N // 333, "| word qty", N // 400,
      "| bad date", N // 500, "| unpaid", N // 50)
