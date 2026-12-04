# Lesson 1.8: the same four rules in a different order give the same totals but different reason counts.
import sqlite3, itertools
from common import versions
from pipe import valid_date
versions()
con = sqlite3.connect("run/shop.db")
known = {p for (p,) in con.execute("SELECT product_id FROM raw_products")}
rows = con.execute("SELECT line_no, order_id, product_id, qty, order_date FROM raw_orders ORDER BY line_no").fetchall()
tests = {"bad_qty": lambda r: not r[3].isdigit(), "unknown_product": lambda r: r[2] not in known, "bad_date": lambda r: not valid_date(r[4])}
def run(order):
    seen, counts, kept = set(), {}, 0
    for r in rows:
        reason = "duplicate" if r[1] in seen else next((n for n in order if tests[n](r)), None)
        seen.add(r[1])
        if reason: counts[reason] = counts.get(reason, 0) + 1
        else: kept += 1
    return kept, dict(sorted(counts.items()))
print("duplicate rule always first; the other three tried in all six orders")
for order in itertools.permutations(tests):
    kept, counts = run(order)
    print(" ", "/".join(o.split("_")[1] for o in order), "| kept", kept, "|", counts)
