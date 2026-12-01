# Lesson 15 step 3 (python 3.10.12): compares the LibreOffice DataPilot cells (p15_uno.json) with plain Python on the same 30 rows. Excel not run.
import json, collections
rows = json.load(open("/tmp/p15rows.json")); o = json.load(open("/tmp/p15_uno.json"))
def cells(g):
    return {r[0]: r[1:] for r in g if r and r[0] not in ("", "Filter") and not r[0].startswith("#")}
def num(s): return float(s.replace("%", ""))
bad = 0
def chk(label, pv, py, tol=1e-6):
    global bad
    ok = abs(pv - py) < tol; bad += not ok
    print(f"{label} | pivot {pv:g} | Python {py:g}" + ("" if ok else " | DIFF"))
def by(key, fn, rs=rows):
    d = collections.defaultdict(list)
    for r in rs: d[key(r)].append(r)
    return {k: fn(v) for k, v in d.items()}
reg = lambda r: r[1]; amt = lambda r: r[4]
print("rows", len(rows), "| total amount", sum(amt(r) for r in rows), "| total qty", sum(r[3] for r in rows))
print("--- 1 sum by region")
e1 = cells(o["e1"]); py = by(reg, lambda v: sum(amt(x) for x in v))
for k in sorted(py): chk("region " + k, num(e1[k][0]), py[k])
chk("grand total", num(e1["Total Result"][0]), sum(amt(r) for r in rows))
print("--- 2 region by product")
hdr = [r for r in o["e2"] if r[0] == "region"][0]; e2 = cells(o["e2"])
for k in sorted(py):
    for j, p in enumerate(hdr[1:4]):
        chk(f"{k} {p}", num(e2[k][j]), sum(amt(r) for r in rows if r[1] == k and r[2] == p))
print("--- 3 summary functions by region")
for nm, f in (("count", len), ("avg", lambda v: sum(map(amt, v)) / len(v)), ("max", lambda v: max(map(amt, v))), ("min", lambda v: min(map(amt, v)))):
    pv = cells(o["f_" + nm]); pyv = by(reg, lambda v, f=f: f(v) if nm == "count" else f(v))
    for k in sorted(pyv): chk(f"{nm} {k}", num(pv[k][0]), pyv[k], 1e-6)
    allv = {"count": len(rows), "avg": sum(map(amt, rows)) / len(rows), "max": max(map(amt, rows)), "min": min(map(amt, rows))}[nm]
    chk(f"{nm} grand total", num(pv["Total Result"][0]), allv)
ra = by(reg, lambda v: sum(map(amt, v)) / len(v))
print("average of the three region averages", round(sum(ra.values()) / 3, 4), "| pivot grand average", round(num(cells(o["f_avg"])["Total Result"][0]), 4))
print("--- 4 filter East only (two regions hidden)")
fe = [r for r in o["filter_east"] if r[0] or r[1]]
print("rows shown", [(r[0], r[1], r[2]) for r in fe[1:]])
chk("East total with the filter", num(fe[-1][2]), py["East"])
print("--- 5 percent of grand total")
pc = cells(o["pct"]); tot = sum(amt(r) for r in rows)
for k in sorted(py): chk("share " + k + " (percent)", num(pc[k][0]), round(py[k] / tot * 100, 2), 0.006)
print("shares add up to", pc["Total Result"][0])
print("--- 6 group dates by month")
gm = cells(o["group_months"]); mn = {"Jan": "01", "Feb": "02", "Mar": "03"}
for m in ("Jan", "Feb", "Mar"):
    chk("month " + m, num(gm[m][0]), sum(amt(r) for r in rows if r[0][5:7] == mn[m]))
chk("grand total", num(gm["Total Result"][0]), tot)
print("rows per month", {m: sum(1 for r in rows if r[0][5:7] == mn[m]) for m in mn})
print("--- 7 lab: product by month")
hdr = [r for r in o["lab_months"] if r[0] == "product"][0]; lm = cells(o["lab_months"])
for p in ("Ink", "Paper", "Pens"):
    for j, m in enumerate(hdr[1:4]):
        chk(f"{p} {m}", num(lm[p][j]), sum(amt(r) for r in rows if r[2] == p and r[0][5:7] == mn[m]))
lq = cells(o["lab_qty"])
for p in ("Ink", "Paper", "Pens"): chk("qty " + p, num(lq[p][0]), sum(r[3] for r in rows if r[2] == p))
print("share of Paper in total amount", round(sum(amt(r) for r in rows if r[2] == "Paper") / tot, 4), "| average price per unit overall (amount / qty)", round(tot / sum(r[3] for r in rows), 4))
print("DIFFS:", bad)
