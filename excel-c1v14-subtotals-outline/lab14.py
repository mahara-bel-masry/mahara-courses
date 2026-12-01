# Lesson 14 lab: 20 invented rows, Subtotal report per region with Sum, Count, Average, Max by SUBTOTAL formulas (LibreOffice 26.8.3) compared with Python.
import itertools, openpyxl, random
from common import calc
random.seed(7)
regs = ["Cairo", "Giza", "Alex", "Aswan"]
rows = [(random.choice(regs), "C%02d" % (i + 1), random.randrange(400, 7000, 25)) for i in range(20)]
srt = sorted(rows, key=lambda x: (x[0], x[1]))
print("rows", len(rows), "| distinct regions", len({x[0] for x in rows}), "| total by Python", sum(x[2] for x in rows))
wb = openpyxl.Workbook(); ws = wb.active; ws.append(["region", "code", "amount"])
r = 2; blocks = []
for k, g in itertools.groupby(srt, key=lambda x: x[0]):
    g = list(g); s = r
    for x in g: ws.append(list(x)); r += 1
    for j, fn in enumerate([9, 2, 1, 4]): ws.cell(r, 3 + j, f"=SUBTOTAL({fn},C{s}:C{r-1})")
    ws.cell(r, 1, k + " Total"); blocks.append((k, r, g)); r += 1
ws.cell(r, 1, "Grand Total")
for j, fn in enumerate([9, 2, 1, 4]): ws.cell(r, 3 + j, f"=SUBTOTAL({fn},C2:C{r-1})")
gt = r
for k, rr, g in blocks: ws.cell(rr, 7, f"=C{rr}/C{gt}")
ws.cell(gt, 7, "=" + "+".join(f"G{rr}" for _, rr, _ in blocks))
p = "/tmp/lab14.xlsx"; wb.save(p); w = calc(p).active; bad = 0
for k, rr, g in blocks:
    a = [x[2] for x in g]; py = (sum(a), len(a), sum(a) / len(a), max(a)); lo = tuple(w.cell(rr, 3 + j).value for j in range(4))
    ok = all(abs(py[j] - lo[j]) < 1e-9 for j in range(4)); bad += not ok
    print("lab", k, "| sum, count, average, max by formula:", tuple(round(v, 2) for v in lo), "| Python:", tuple(round(v, 2) for v in py), "| share of total", round(w.cell(rr, 7).value, 4))
a = [x[2] for x in rows]; lo = tuple(w.cell(gt, 3 + j).value for j in range(4)); py = (sum(a), len(a), sum(a) / len(a), max(a))
bad += not all(abs(py[j] - lo[j]) < 1e-9 for j in range(4))
print("lab grand | formulas:", tuple(round(v, 2) for v in lo), "| Python:", tuple(round(v, 2) for v in py), "| shares add to", round(w.cell(gt, 7).value, 6), "| DIFFS:", bad)
print("grand average equals average of the region averages?", round(py[2], 4), "vs", round(sum(sum(x[2] for x in g) / len(g) for _, _, g in blocks) / len(blocks), 4))
