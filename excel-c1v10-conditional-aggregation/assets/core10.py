# Lesson 10 core run: SUMIF(S), COUNTIF(S), AVERAGEIF(S), MAXIFS, MINIFS, SUMPRODUCT behaviour on LibreOffice
import re, datetime, openpyxl
from common import calc
wb = openpyxl.Workbook(); ws = wb.active
data = [("A", "north", 100), ("B", "south", 250), ("A", "south", 50), ("C", "north", 300), ("a", "north", 70), ("AB", "south", 40), ("B", "north", None), ("A", "north", "90")]
for i, (k, r, v) in enumerate(data, 2):
    ws.cell(i, 1, k); ws.cell(i, 2, r); ws.cell(i, 3, v)
ws["A1"] = "key"; ws["B1"] = "region"; ws["C1"] = "value"
ws["E2"] = "A"; ws["E3"] = 100
ws["F2"] = datetime.date(2026, 11, 1); ws["F3"] = datetime.date(2026, 11, 10)
ws["H2"] = datetime.date(2026, 11, 5); ws["H3"] = datetime.date(2026, 11, 15)
ws["G2"] = 10; ws["G3"] = 20
ws["J2"] = 1; ws["J3"] = 2; ws["J4"] = 3
ws["K2"] = 10; ws["K3"] = 20; ws["K4"] = 30
ws["L2"] = 10; ws["L3"] = "x"; ws["L4"] = 30
def X(f): return re.sub(r'(?<![A-Za-z_.])(MAXIFS|MINIFS|IFNA)\(', r'_xlfn.\1(', f)
cases = [
 ("SUMIF equal text", '=SUMIF(A2:A9,"A",C2:C9)'),
 ("SUMIF case a vs A", '=SUMIF(A2:A9,"a",C2:C9)'),
 ("SUMIF operator >100", '=SUMIF(C2:C9,">100")'),
 ("SUMIF sum_range omitted", '=SUMIF(C2:C9,">=100")'),
 ("SUMIF cell ref criteria", '=SUMIF(A2:A9,E2,C2:C9)'),
 ("SUMIF operator joined to cell", '=SUMIF(C2:C9,">"&E3)'),
 ("SUMIF wildcard A*", '=SUMIF(A2:A9,"A*",C2:C9)'),
 ("SUMIF wildcard A?", '=SUMIF(A2:A9,"A?",C2:C9)'),
 ("SUMIF text number cell ignored?", '=SUMIF(A2:A9,"A",C2:C9)-SUMIF(A2:A5,"A",C2:C5)'),
 ("SUM of C (text 90 ignored)", '=SUM(C2:C9)'),
 ("SUMIF not equal", '=SUMIF(A2:A9,"<>A",C2:C9)'),
 ("SUMIFS two criteria", '=SUMIFS(C2:C9,A2:A9,"A",B2:B9,"north")'),
 ("SUMIFS size mismatch", '=SUMIFS(C2:C9,A2:A8,"A")'),
 ("SUMIF size mismatch (range vs sum_range)", '=SUMIF(A2:A9,"A",C2:C8)'),
 ("SUMIFS date window", '=SUMIFS(G2:G3,F2:F3,">="&DATE(2026,11,1),F2:F3,"<"&DATE(2026,11,10))'),
 ("COUNTIF A", '=COUNTIF(A2:A9,"A")'),
 ("COUNTIF A*", '=COUNTIF(A2:A9,"A*")'),
 ("COUNTIF blank count", '=COUNTIF(C2:C9,"")'),
 ("COUNTBLANK", '=COUNTBLANK(C2:C9)'),
 ("COUNTIF <>blank style", '=COUNTIF(C2:C9,"<>")'),
 ("COUNTIF number 100", '=COUNTIF(C2:C9,100)'),
 ("COUNTIF text 90 as >50", '=COUNTIF(C2:C9,">50")'),
 ("COUNTIFS two criteria", '=COUNTIFS(A2:A9,"A",B2:B9,"north")'),
 ("COUNTIFS between", '=COUNTIFS(C2:C9,">=50",C2:C9,"<=250")'),
 ("COUNTIF empty cell as criteria", '=COUNTIF(C2:C9,D2)'),
 ("AVERAGEIF A", '=AVERAGEIF(A2:A9,"A",C2:C9)'),
 ("AVERAGEIF no match", '=AVERAGEIF(A2:A9,"Z",C2:C9)'),
 ("AVERAGEIF blank avg cell ignored", '=AVERAGEIF(A2:A9,"B",C2:C9)'),
 ("AVERAGEIFS two", '=AVERAGEIFS(C2:C9,A2:A9,"A",B2:B9,"north")'),
 ("AVERAGEIFS no match", '=AVERAGEIFS(C2:C9,A2:A9,"Z")'),
 ("IFNA-free guard IFERROR avg", '=IFERROR(AVERAGEIF(A2:A9,"Z",C2:C9),"none")'),
 ("MAXIFS", '=MAXIFS(C2:C9,A2:A9,"A")'),
 ("MAXIFS no match", '=MAXIFS(C2:C9,A2:A9,"Z")'),
 ("MINIFS", '=MINIFS(C2:C9,B2:B9,"north")'),
 ("MINIFS no match", '=MINIFS(C2:C9,A2:A9,"Z")'),
 ("MAXIFS size mismatch", '=MAXIFS(C2:C9,A2:A7,"A")'),
 ("SUMPRODUCT basic", '=SUMPRODUCT(J2:J4,K2:K4)'),
 ("SUMPRODUCT text as zero", '=SUMPRODUCT(J2:J4,L2:L4)'),
 ("SUMPRODUCT size mismatch", '=SUMPRODUCT(J2:J4,K2:K3)'),
 ("SUMPRODUCT conditional --", '=SUMPRODUCT(--(A2:A9="A"),C2:C9)'),
 ("SUMPRODUCT conditional * (text 90)", '=SUMPRODUCT((A2:A9="A")*(B2:B9="north")*C2:C9)'),
 ("SUMPRODUCT comma form with bool", '=SUMPRODUCT((A2:A9="A")*1,C2:C9)'),
 ("SUMPRODUCT count", '=SUMPRODUCT((A2:A9="A")*(B2:B9="north"))'),
 ("OR via two SUMIFS", '=SUMIFS(C2:C9,B2:B9,"north")+SUMIFS(C2:C9,B2:B9,"south")'),
 ("OR via SUM of array", '=SUM(SUMIFS(C2:C9,A2:A9,{"A","B"}))'),
]
for i, (n, f) in enumerate(cases, 2):
    ws.cell(i, 14, n); ws.cell(i, 15, X(f))
p = "/downloads/dabi/x10/data/core10.xlsx"; wb.save(p)
r = calc(p).active
for i, (n, f) in enumerate(cases, 2):
    v = r.cell(i, 15).value
    print(f"{n:42} {f:78} -> {v!r}")
