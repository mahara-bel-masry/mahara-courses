# Lesson 13 lab: clean the 24-invoice scenario step by step, re-run the quality log after each step (Python 3.10.12 only, no Excel, no LibreOffice).
import datetime as dt, re
D = dt.date
exec(open("scenario13.py").read().split("L = 25")[0].split("wb = openpyxl")[0].replace("import datetime as dt, openpyxl", "import datetime as dt"))
def isnum(x): return isinstance(x, (int, float)) and not isinstance(x, bool)
def log(rows):
    c = {}
    keys = [r[0] for r in rows]
    c["key repeated"] = sum(keys.count(k) > 1 for k in keys)
    c["whole row repeated"] = sum([tuple(x) for x in rows].count(tuple(r)) > 1 for r in rows)
    c["amount not a number above zero"] = sum(not (isnum(r[4]) and r[4] > 0) for r in rows)
    c["date not a date in Q1"] = sum(not (isinstance(r[3], D) and D(2026,1,1) <= r[3] <= D(2026,3,31)) for r in rows)
    c["status outside list"] = sum(r[5] not in ("Open", "Paid") for r in rows)
    c["name with outer spaces"] = sum(r[1] != r[1].strip() for r in rows)
    c["name differs only by case"] = sum(any(o is not r and o[1].strip().casefold() == r[1].strip().casefold() and o[1].strip() != r[1].strip() for o in rows) for r in rows)
    return c
def show(step, rows):
    c = log(rows); print(f"{step} | rows {len(rows)} | total violations {sum(c.values())} |", "; ".join(f"{k} {v}" for k, v in c.items()))
show("0 as received", rows)
for r in rows:
    r[1] = " ".join(r[1].split()).title()
show("1 trim and title-case names", rows)
for r in rows:
    if isinstance(r[4], str): r[4] = float(r[4].replace(",", ""))
    if isinstance(r[3], str): r[3] = D.fromisoformat(r[3])
show("2 text amounts and text date converted", rows)
for r in rows: r[5] = r[5].strip().capitalize()
show("3 status trimmed and capitalised", rows)
seen, out = set(), []
for r in rows:
    if tuple(r) in seen: continue
    seen.add(tuple(r)); out.append(r)
rows = out
show("4 whole-row duplicate removed", rows)
print("left for a human to decide:", [(r[0], r[4], str(r[3])) for r in rows if r[0] in [k for k in [x[0] for x in rows] if [x[0] for x in rows].count(k) > 1] or not r[4] > 0 or not (D(2026,1,1) <= r[3] <= D(2026,3,31))])
print("total amount after cleaning:", sum(r[4] for r in rows))
