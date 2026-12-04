import csv, sqlite3, sys, datetime, os
def versions(): print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
def read_raw(path="data/orders_raw.csv"):
    return list(csv.DictReader(open(path, newline="")))
def split_rows(rows):
    good, bad, seen = [], [], set()
    for r in rows:
        reason = None
        if r["order_id"] in seen: reason = "duplicate order_id"
        elif not r["customer_id"]: reason = "missing customer_id"
        else:
            try:
                q = int(r["qty"]); p = float(r["unit_price"]); datetime.date.fromisoformat(r["order_date"])
                if q <= 0: reason = "qty not positive"
            except ValueError: reason = "bad number or date"
        if reason: bad.append((r["order_id"], reason))
        else:
            seen.add(r["order_id"])
            good.append((int(r["order_id"]), r["customer_id"], r["product_id"], q, p,
                         r["order_date"]))
    return good, bad
