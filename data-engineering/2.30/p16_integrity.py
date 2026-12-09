import os, sqlite3
from common import versions, rule, DATA
versions()
rule("checks that catch a bad load before anyone reads the numbers")
c = sqlite3.connect(os.path.join(DATA, "web.db"))
rows = c.execute("SELECT name, price, stock FROM products").fetchall()
checks = []
checks.append(("row count is 7", len(rows) == 7))
checks.append(("no empty name", all(r[0].strip() for r in rows)))
checks.append(("every price above zero", all(r[1] > 0 for r in rows)))
checks.append(("no negative stock", all(r[2] >= 0 for r in rows)))
checks.append(("cheapest 35", min(r[1] for r in rows) == 35))
checks.append(("dearest 320", max(r[1] for r in rows) == 320))
checks.append(("stock total 164", sum(r[2] for r in rows) == 164))
for name, ok in checks:
    print(("PASS " if ok else "FAIL ") + name)
print("all checks", "PASS" if all(ok for _, ok in checks) else "FAIL")
c.close()
