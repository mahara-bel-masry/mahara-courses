# Lesson 14 core run: Subtotal logic with SUBTOTAL formulas in LibreOffice 26.8.3 compared with Python. Excel's Subtotal command was NOT run.
import os, subprocess, tempfile, itertools, openpyxl, datetime as dt
from common import calc, LO
rows = [("East","Omar Foods",5800),("West","Sara Pharma",3200),("East","Adel Paper",1250),("North","Nour Steel",12500),("West","Mona Cables",9800),
        ("East","Karim Tools",7400),("North","Dina Dairy",2650),("West","Hana Trading",15000),("North","Omar Foods",880),("East","Sara Pharma",6100),
        ("West","Nour Steel",4700),("North","Adel Paper",23000),("East","Mona Cables",1900),("North","Karim Tools",3350),("East","Dina Dairy",8200)]
print("rows", len(rows), "| sum by Python", sum(r[2] for r in rows))
# 1 how many group breaks does "at each change in Region" make on the list as received vs sorted
def breaks(rs): return 1 + sum(1 for a, b in zip(rs, rs[1:]) if a[0] != b[0])
srt = sorted(rows, key=lambda r: r[0])
print("1 groups at each change: as received", breaks(rows), "| after sort by Region", breaks(srt), "| distinct regions", len({r[0] for r in rows}))
# 2 build the Subtotal layout (sorted): detail rows + a subtotal row after each group + grand total, with SUBTOTAL(9) formulas
wb = openpyxl.Workbook(); ws = wb.active; ws.append(["region", "customer", "amount"])
r = 2; starts = []; subrows = []
for k, g in itertools.groupby(srt, key=lambda x: x[0]):
    g = list(g); first = r
    for x in g: ws.append(list(x)); r += 1
    ws.cell(r, 1, k + " Total"); ws.cell(r, 3, f"=SUBTOTAL(9,C{first}:C{r-1})"); ws.cell(r, 4, f"=SUM(C{first}:C{r-1})"); subrows.append((k, r, first, r - 1, sum(x[2] for x in g))); r += 1
ws.cell(r, 1, "Grand Total"); ws.cell(r, 3, f"=SUBTOTAL(9,C2:C{r-1})"); ws.cell(r, 4, f"=SUM(C2:C{r-1})"); ws.cell(r, 5, f"=SUM(C2:C{r-1})-SUBTOTAL(9,C2:C{r-1})")
gt = r
ws.cell(r + 1, 3, f"=SUBTOTAL(1,C2:C{r-1})"); ws.cell(r + 1, 4, f"=AVERAGE(C2:C{r-1})")
ws.cell(r + 2, 3, f"=SUBTOTAL(2,C2:C{r-1})"); ws.cell(r + 2, 4, f"=COUNT(C2:C{r-1})")
p = "/tmp/core14.xlsx"; wb.save(p); w = calc(p).active
d = 0
for k, rr, a, b, py in subrows:
    v = w.cell(rr, 3).value; print("2 subtotal", k, "rows", a, "to", b, "| SUBTOTAL 9:", v, "| Python:", py, "| SUM of the same cells:", w.cell(rr, 4).value); d += (v != py)
print("2 grand total SUBTOTAL 9:", w.cell(gt, 3).value, "| Python", sum(x[2] for x in rows), "| SUM over the whole column:", w.cell(gt, 4).value, "| SUM minus SUBTOTAL (the double count):", w.cell(gt, 5).value, "| sum of the subtotal rows:", sum(s[4] for s in subrows))
d += (w.cell(gt, 3).value != sum(x[2] for x in rows)); print("DIFFS 0 means formulas equal Python; DIFFS:", d)
print("2 grand average from SUBTOTAL 1 over detail:", w.cell(gt + 1, 3).value, "| AVERAGE of the whole column:", round(w.cell(gt + 1, 4).value, 4), "| Python mean of details:", round(sum(x[2] for x in rows) / len(rows), 4), "| mean of the 3 subtotal averages:", round(sum(s[4] / (s[3] - s[2] + 1) for s in subrows) / 3, 4))
print("2 SUBTOTAL 2 count over the column:", w.cell(gt + 2, 3).value, "| COUNT:", w.cell(gt + 2, 4).value)
# 3 hidden rows: function 9 vs 109
wb = openpyxl.Workbook(); ws = wb.active
for i, v in enumerate([10, 20, 30, 40, 50], 1): ws.cell(i, 1, v)
ws.row_dimensions[2].hidden = True
ws["B1"] = "=SUBTOTAL(9,A1:A5)"; ws["B2"] = "=SUBTOTAL(109,A1:A5)"; ws["B3"] = "=SUM(A1:A5)"; ws["B4"] = "=SUBTOTAL(2,A1:A5)"; ws["B5"] = "=SUBTOTAL(102,A1:A5)"
p = "/tmp/hid14.xlsx"; wb.save(p); w = calc(p).active
print("3 row 2 (value 20) hidden by hand: SUBTOTAL 9", w["B1"].value, "| 109", w["B2"].value, "| SUM", w["B3"].value, "| SUBTOTAL 2", w["B4"].value, "| 102", w["B5"].value)
# 4 outline levels round trip through LibreOffice
wb = openpyxl.Workbook(); ws = wb.active; ws.append(["region", "customer", "amount"])
r = 2
for k, g in itertools.groupby(srt, key=lambda x: x[0]):
    g = list(g)
    for x in g:
        ws.append(list(x)); ws.row_dimensions[r].outlineLevel = 1; r += 1
    ws.cell(r, 1, k + " Total"); r += 1
ws.sheet_properties.outlinePr.summaryBelow = True
p = "/tmp/out14.xlsx"; wb.save(p); od = tempfile.mkdtemp()
subprocess.run([LO, "--headless", "--convert-to", "xlsx", "--outdir", od, p], capture_output=True, timeout=240)
w2 = openpyxl.load_workbook(os.path.join(od, "out14.xlsx")).active
lv = [(i, w2.row_dimensions[i].outlineLevel) for i in range(2, r)]
print("4 outline level per row after a LibreOffice round trip:", "".join(str(l) for _, l in lv), "| rows at level 1:", sum(1 for _, l in lv if l == 1), "| rows at level 0:", sum(1 for _, l in lv if l == 0), "| summaryBelow:", w2.sheet_properties.outlinePr.summaryBelow if w2.sheet_properties.outlinePr else None)
