# Lesson 15 step 3b (python 3.10.12): checks the extra LibreOffice DataPilot layouts (p15_uno2.json) against plain Python. Excel not run.
import json
rows = json.load(open("/tmp/p15rows.json")); o = json.load(open("/tmp/p15_uno2.json"))
bad = 0
def num(s): return float(s.replace("%", ""))
def chk(label, pv, py, tol=1e-6):
    global bad
    ok = abs(pv - py) < tol; bad += not ok
    print(f"{label} | pivot {pv:g} | Python {py:g}" + ("" if ok else " | DIFF"))
A = lambda f: sum(r[4] for r in rows if f(r))
regs = ["East", "North", "West"]; prods = ["Ink", "Paper", "Pens"]; tot = A(lambda r: True)
print("--- 8 nested rows: region then product")
cur = None
for r in o["nested"][3:]:
    if r[0] and r[0] != "Total Result": cur = r[0]
    if r[1]: chk(f"{cur} {r[1]}", num(r[2]), A(lambda x, c=cur, p=r[1]: x[1] == c and x[2] == p))
print("rows in the nested table: 9 detail rows and 1 Total Result row, the region name shows only on the first row of each region")
print("--- 9 percent of row total")
hdr = [r for r in o["row_pct"] if r[0] == "region"][0]
for r in o["row_pct"]:
    if r[0] in regs:
        for j, p in enumerate(prods):
            chk(f"row share {r[0]} {p} (percent)", num(r[1 + j]), round(A(lambda x, c=r[0], q=p: x[1] == c and x[2] == q) / A(lambda x, c=r[0]: x[1] == c) * 100, 2), 0.006)
tr = [r for r in o["row_pct"] if r[0] == "Total Result"][0]
for j, p in enumerate(prods): chk(f"all regions share {p} (percent)", num(tr[1 + j]), round(A(lambda x, q=p: x[2] == q) / tot * 100, 2), 0.006)
print("--- 10 percent of column total")
for r in o["col_pct"]:
    if r[0] in regs:
        for j, p in enumerate(prods):
            chk(f"column share {r[0]} {p} (percent)", num(r[1 + j]), round(A(lambda x, c=r[0], q=p: x[1] == c and x[2] == q) / A(lambda x, q=p: x[2] == q) * 100, 2), 0.006)
print("--- 11 running total and difference from the previous month")
mn = {"Jan": "01", "Feb": "02", "Mar": "03"}; ms = [A(lambda x, m=m: x[0][5:7] == mn[m]) for m in mn]
run = {r[0]: r[1] for r in o["running"] if r[0] in mn}; dif = {r[0]: r[1] for r in o["diff_prev"] if r[0] in mn}
chk("running total Jan", num(run["Jan"]), ms[0]); chk("running total Feb", num(run["Feb"]), ms[0] + ms[1]); chk("running total Mar", num(run["Mar"]), sum(ms))
print("Jan difference cell is empty:", repr(dif["Jan"]))
chk("difference Feb minus Jan", num(dif["Feb"]), ms[1] - ms[0]); chk("difference Mar minus Feb", num(dif["Mar"]), ms[2] - ms[1])
print("DIFFS:", bad)
