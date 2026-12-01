# Lesson 14 scenario: 24 invented sales rows, nested subtotals Region then Month built with SUBTOTAL formulas (LibreOffice 26.8.3), compared with Python. Excel not run.
import itertools, openpyxl, random
from common import calc
random.seed(14)
regs = ["East", "North", "West"]; months = ["Jan", "Feb", "Mar"]
rows = [(random.choice(regs), random.choice(months), random.randrange(500, 9000, 50)) for _ in range(24)]
mo = {m: i for i, m in enumerate(months)}
srt = sorted(rows, key=lambda x: (x[0], mo[x[1]]))
print("rows", len(rows), "| total by Python", sum(x[2] for x in rows))
wb = openpyxl.Workbook(); ws = wb.active; ws.append(["region", "month", "amount"])
r = 2; inner = []; outer = []
for reg, g1 in itertools.groupby(srt, key=lambda x: x[0]):
    g1 = list(g1); rstart = r; mrows = []
    for mon, g2 in itertools.groupby(g1, key=lambda x: x[1]):
        g2 = list(g2); s = r
        for x in g2: ws.append([x[0], x[1], x[2]]); ws.row_dimensions[r].outlineLevel = 2; r += 1
        ws.cell(r, 1, reg); ws.cell(r, 2, mon + " Total"); ws.cell(r, 3, f"=SUBTOTAL(9,C{s}:C{r-1})"); ws.row_dimensions[r].outlineLevel = 1
        inner.append((reg, mon, r, sum(x[2] for x in g2), len(g2))); mrows.append(r); r += 1
    ws.cell(r, 1, reg + " Total"); ws.cell(r, 3, f"=SUBTOTAL(9,C{rstart}:C{r-1})"); ws.cell(r, 4, f"=SUM(C{rstart}:C{r-1})")
    ws.cell(r, 5, "=" + "+".join(f"C{m}" for m in mrows))
    outer.append((reg, r, sum(x[2] for x in g1), len(g1))); r += 1
ws.cell(r, 1, "Grand Total"); ws.cell(r, 3, f"=SUBTOTAL(9,C2:C{r-1})"); gt = r
p = "/tmp/scen14.xlsx"; wb.save(p); w = calc(p).active; bad = 0
for reg, mon, rr, py, n in inner:
    v = w.cell(rr, 3).value; bad += v != py; print("month subtotal", reg, mon, "rows", n, "| formula", v, "| Python", py)
for reg, rr, py, n in outer:
    v = w.cell(rr, 3).value; bad += v != py
    print("region subtotal", reg, "rows", n, "| SUBTOTAL 9 over the whole block:", v, "| Python", py, "| SUM over the same block:", w.cell(rr, 4).value, "| sum of its month subtotal cells:", w.cell(rr, 5).value)
v = w.cell(gt, 3).value; bad += v != sum(x[2] for x in rows)
print("grand total SUBTOTAL 9:", v, "| Python", sum(x[2] for x in rows), "| DIFFS:", bad)
print("subtotal rows added:", len(inner) + len(outer) + 1, "| sheet rows now", gt, "| outline levels used: detail 2, month subtotal 1, region and grand total 0")
# hide the detail (level 2) rows by hand, as a collapse to level 2 would: 9 versus 109
wb = openpyxl.load_workbook(p)
w1 = wb.active
for i in range(2, gt):
    if w1.row_dimensions[i].outlineLevel == 2: w1.row_dimensions[i].hidden = True
w1.cell(gt + 1, 3, f"=SUBTOTAL(9,C2:C{gt-1})"); w1.cell(gt + 2, 3, f"=SUBTOTAL(109,C2:C{gt-1})"); w1.cell(gt + 3, 3, f"=SUBTOTAL(109,C2:C{gt-1})-SUBTOTAL(9,C2:C{gt-1})")
p2 = "/tmp/scen14b.xlsx"; wb.save(p2); w = calc(p2).active
print("detail rows hidden by hand: SUBTOTAL 9", w.cell(gt + 1, 3).value, "| SUBTOTAL 109", w.cell(gt + 2, 3).value, "| Python total of the month subtotals:", sum(i[3] for i in inner))
print("hidden rows:", sum(1 for i in range(2, gt) if w1.row_dimensions[i].hidden))
