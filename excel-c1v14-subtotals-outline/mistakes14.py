# Lesson 14 mistakes run (LibreOffice 26.8.3 and Python), each case once.
import openpyxl, itertools
from common import calc
def breaks(rs): return 1 + sum(1 for a, b in zip(rs, rs[1:]) if a != b)
wb = openpyxl.Workbook(); ws = wb.active
ws["A1"] = 5800; ws["A2"] = "1900"; ws["A3"] = 4700; ws["A4"] = None; ws["A5"] = 100
ws["B1"] = "=SUBTOTAL(9,A1:A5)"; ws["B2"] = "=SUM(A1:A5)"; ws["B3"] = "=SUBTOTAL(2,A1:A5)"; ws["B4"] = "=SUBTOTAL(3,A1:A5)"
ws["C1"] = "=SUBTOTAL(1,A1:A5)"
p = "/tmp/m14.xlsx"; wb.save(p); w = calc(p).active
print("1 text amount and an empty cell inside the range: SUBTOTAL 9", w["B1"].value, "| SUM", w["B2"].value, "| SUBTOTAL 2 (count of numbers)", w["B3"].value, "| SUBTOTAL 3 (count of non-empty)", w["B4"].value, "| SUBTOTAL 1 average", w["C1"].value, "| Python sum of the numbers", 5800 + 4700 + 100)
reg = ["East", "East", "East ", "East", "West", "West", "north", "North"]
print("2 region labels", reg, "| groups at each change:", breaks(reg), "| after strip and title-case:", breaks([x.strip().title() for x in reg]))
reg2 = ["East", "East", "", "East", "West", "West"]
print("3 a blank row inside the sorted list: groups at each change", breaks(reg2), "| without the blank row", breaks([x for x in reg2 if x]))
srt = sorted(["East", "East Total", "West", "East", "West Total", "West", "Grand Total"])
print("4 sort again after the subtotal rows are in: order is", srt)
wb = openpyxl.Workbook(); ws = wb.active
for i, v in enumerate([100, 200, 300], 1): ws.cell(i, 1, v)
ws["A4"] = "=SUBTOTAL(9,A1:A3)"; ws["A5"] = "=SUBTOTAL(9,A1:A4)"; ws["A6"] = "=SUM(A1:A4)"; ws["A7"] = "=SUBTOTAL(9,A1:A3)+A4"
ws["B1"] = "=SUBTOTAL(9,A1:A3,A5)"
p = "/tmp/m14b.xlsx"; wb.save(p); w = calc(p).active
print("5 range 100,200,300 and a SUBTOTAL cell under it: SUBTOTAL over the range with that cell", w["A5"].value, "| SUM of the same range", w["A6"].value, "| adding the subtotal cell by hand", w["A7"].value)
wb = openpyxl.Workbook(); ws = wb.active
for i, v in enumerate([10, 20, 30, 40], 1): ws.cell(i, 1, v)
ws["B1"] = "=SUBTOTAL(1,A1:A4)"; ws["B2"] = "=SUBTOTAL(101,A1:A4)"; ws["B3"] = "=SUBTOTAL(4,A1:A4)"; ws["B4"] = "=SUBTOTAL(5,A1:A4)"; ws["B5"] = "=SUBTOTAL(104,A1:A4)"
ws["B6"] = "=SUBTOTAL(9,A1:A4)/SUBTOTAL(2,A1:A4)"
ws.row_dimensions[1].hidden = True
p = "/tmp/m14c.xlsx"; wb.save(p); w = calc(p).active
print("6 row 1 (value 10) hidden by hand: SUBTOTAL 1", w["B1"].value, "| 101", w["B2"].value, "| MAX 4", w["B3"].value, "| MIN 5", w["B4"].value, "| 104", w["B5"].value, "| 9 divided by 2", w["B6"].value)
