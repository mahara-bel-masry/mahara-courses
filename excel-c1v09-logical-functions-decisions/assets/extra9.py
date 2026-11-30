# Lesson 9 extra run for mistakes 14 and 15 worked examples
import openpyxl
from common import calc
wb = openpyxl.Workbook(); ws = wb.active
ws["A1"] = 5; ws["A2"] = 90; ws["A3"] = 91
ws["B1"] = '=IF(A1>30,1,"none")'; ws["B2"] = '=IF(A1>3,1,"none")'
cases = [
 ("mix number branch +1 (A1=5)", '=IF(A1>3,1,"none")+1'),
 ("mix text branch +1 (A1=5, test false)", '=IF(A1>30,1,"none")+1'),
 ("SUM over two cells (B1 text none, B2 number 1)", "=SUM(B1:B2)"),
 ("SUM direct of two IF results", '=SUM(IF(A1>30,1,"none"),IF(A1>3,1,"none"))'),
 ("boundary 90 with >90", '=IF(A2>90,"legal","escalate")'),
 ("boundary 90 with >=90", '=IF(A2>=90,"legal","escalate")'),
 ("boundary 91 with >90", '=IF(A3>90,"legal","escalate")'),
]
for i, (n, f) in enumerate(cases, 5): ws.cell(i, 3, n); ws.cell(i, 4, f)
p = "/downloads/dabi/x9/data/extra9.xlsx"; wb.save(p); r = calc(p).active
for i, (n, f) in enumerate(cases, 5): print(f"{n:42} {f:50} -> {r.cell(i,4).value!r}")
