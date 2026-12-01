# Lesson 14 extras: shares and month totals for the 24-row scenario by SUMIF formulas (LibreOffice 26.8.3) compared with Python; first rows of the sorted list.
import random, openpyxl
from common import calc
random.seed(14)
regs = ["East", "North", "West"]; months = ["Jan", "Feb", "Mar"]
rows = [(random.choice(regs), random.choice(months), random.randrange(500, 9000, 50)) for _ in range(24)]
mo = {m: i for i, m in enumerate(months)}; srt = sorted(rows, key=lambda x: (x[0], mo[x[1]]))
print("first 6 rows after sorting by region then month:", srt[:6])
print("first 6 rows as received:", rows[:6])
wb = openpyxl.Workbook(); ws = wb.active
for x in rows: ws.append(list(x))
ws["E1"] = "=SUMIF(A1:A24,\"East\",C1:C24)"; ws["E2"] = "=SUMIF(A1:A24,\"North\",C1:C24)"; ws["E3"] = "=SUMIF(A1:A24,\"West\",C1:C24)"
ws["F1"] = "=SUMIF(B1:B24,\"Jan\",C1:C24)"; ws["F2"] = "=SUMIF(B1:B24,\"Feb\",C1:C24)"; ws["F3"] = "=SUMIF(B1:B24,\"Mar\",C1:C24)"
ws["G1"] = "=SUM(C1:C24)"; ws["H1"] = "=SUMIFS(C1:C24,A1:A24,\"West\",B1:B24,\"Mar\")"; ws["H2"] = "=COUNTIFS(A1:A24,\"East\",B1:B24,\"Jan\")"
p = "/tmp/ex14.xlsx"; wb.save(p); w = calc(p).active
tot = sum(x[2] for x in rows); bad = 0
for i, g in enumerate(regs, 1):
    py = sum(x[2] for x in rows if x[0] == g); bad += w.cell(i, 5).value != py
    print("region", g, "| SUMIF", w.cell(i, 5).value, "| Python", py, "| share", round(py / tot, 4))
for i, m in enumerate(months, 1):
    py = sum(x[2] for x in rows if x[1] == m); bad += w.cell(i, 6).value != py
    print("month", m, "| SUMIF", w.cell(i, 6).value, "| Python", py, "| share", round(py / tot, 4))
print("grand", w["G1"].value, "| Python", tot, "| West in March", w["H1"].value, "| East in January rows", w["H2"].value, "| DIFFS", bad + (w["G1"].value != tot))
print("largest single row", max(rows, key=lambda x: x[2]), "| smallest", min(rows, key=lambda x: x[2]), "| rows per region", {g: sum(1 for x in rows if x[0] == g) for g in regs})
