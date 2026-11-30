# Lesson 11 core run (LibreOffice 26.8.3): VLOOKUP, HLOOKUP, MATCH, INDEX, XLOOKUP, XMATCH behaviour
import re, openpyxl
from common import calc
wb = openpyxl.Workbook(); ws = wb.active
tab = [("id", "name", "region", "limit"), (101, "Hana", "CAI", 5000), (102, "Omar", "GIZ", 20000), (103, "Sara", "ALX", 8000), (104, "Omar", "ASW", 3000), ("105", "Nour", "CAI", 7000), ("106 ", "Adel", "GIZ", 9000)]
for i, row in enumerate(tab, 1):
    for j, v in enumerate(row, 1): ws.cell(i, j, v)
# approximate tier table (sorted) and an unsorted copy
for i, (a, b) in enumerate([(0, 0.00), (5000, 0.02), (10000, 0.05), (50000, 0.08)], 10):
    ws.cell(i, 1, a); ws.cell(i, 2, b)
for i, (a, b) in enumerate([(10000, 0.05), (0, 0.00), (50000, 0.08), (5000, 0.02)], 16):
    ws.cell(i, 1, a); ws.cell(i, 2, b)
# two-way table
ws["E10"] = "region"; ws["F10"] = "Q1"; ws["G10"] = "Q2"
for i, (r, q1, q2) in enumerate([("CAI", 10, 12), ("GIZ", 20, 25), ("ALX", 30, 35)], 11):
    ws.cell(i, 5, r); ws.cell(i, 6, q1); ws.cell(i, 7, q2)
# horizontal table
for j, v in enumerate(["key", "A", "B", "C"], 1): ws.cell(22, j, v)
for j, v in enumerate(["val", 1, 2, 3], 1): ws.cell(23, j, v)
ws["I1"] = "Omar"; ws["I2"] = 102; ws["I3"] = "102"; ws["I4"] = 7500; ws["I5"] = 4999.99; ws["I6"] = -1
def X(f): return re.sub(r'(?<![A-Za-z_.])(XLOOKUP|XMATCH)\(', r'_xlfn.\1(', f)
cases = [
 ("VLOOKUP exact", "=VLOOKUP(102,A2:D7,2,FALSE)"),
 ("VLOOKUP exact region col3", "=VLOOKUP(103,A2:D7,3,FALSE)"),
 ("VLOOKUP exact not found", "=VLOOKUP(999,A2:D7,2,FALSE)"),
 ("VLOOKUP col beyond table", "=VLOOKUP(102,A2:D7,5,FALSE)"),
 ("VLOOKUP col 0", "=VLOOKUP(102,A2:D7,0,FALSE)"),
 ("VLOOKUP key text 102", "=VLOOKUP(I3,A2:D7,2,FALSE)"),
 ("VLOOKUP number 105 vs text key", "=VLOOKUP(105,A2:D7,2,FALSE)"),
 ("VLOOKUP text '105'", '=VLOOKUP("105",A2:D7,2,FALSE)'),
 ("VLOOKUP key 106 (stored '106 ')", "=VLOOKUP(106,A2:D7,2,FALSE)"),
 ("VLOOKUP TRIM key text", '=VLOOKUP("106 ",A2:D7,2,FALSE)'),
 ("VLOOKUP dup Omar -> first", '=VLOOKUP("Omar",B2:D7,2,FALSE)'),
 ("VLOOKUP left col impossible", '=VLOOKUP("Sara",A2:D7,1,FALSE)'),
 ("VLOOKUP case omar", '=VLOOKUP("omar",B2:D7,3,FALSE)'),
 ("VLOOKUP wildcard Om*", '=VLOOKUP("Om*",B2:D7,2,FALSE)'),
 ("VLOOKUP approx sorted 7500", "=VLOOKUP(I4,A10:B13,2,TRUE)"),
 ("VLOOKUP approx default sorted 7500", "=VLOOKUP(I4,A10:B13,2)"),
 ("VLOOKUP approx 4999.99", "=VLOOKUP(I5,A10:B13,2,TRUE)"),
 ("VLOOKUP approx 5000", "=VLOOKUP(5000,A10:B13,2,TRUE)"),
 ("VLOOKUP approx below first (-1)", "=VLOOKUP(I6,A10:B13,2,TRUE)"),
 ("VLOOKUP approx UNSORTED 7500", "=VLOOKUP(I4,A16:B19,2,TRUE)"),
 ("VLOOKUP exact UNSORTED 7500", "=VLOOKUP(I4,A16:B19,2,FALSE)"),
 ("VLOOKUP approx UNSORTED 5000", "=VLOOKUP(5000,A16:B19,2,TRUE)"),
 ("VLOOKUP approx UNSORTED 60000", "=VLOOKUP(60000,A16:B19,2,TRUE)"),
 ("HLOOKUP exact B", '=HLOOKUP("B",A22:D23,2,FALSE)'),
 ("HLOOKUP not found", '=HLOOKUP("Z",A22:D23,2,FALSE)'),
 ("MATCH exact 103", "=MATCH(103,A2:A7,0)"),
 ("MATCH exact Omar first", '=MATCH("Omar",B2:B7,0)'),
 ("MATCH not found", "=MATCH(999,A2:A7,0)"),
 ("MATCH approx 7500 sorted", "=MATCH(I4,A10:A13,1)"),
 ("MATCH default match_type 7500", "=MATCH(I4,A10:A13)"),
 ("MATCH wildcard Sa*", '=MATCH("Sa*",B2:B7,0)'),
 ("INDEX row 3 col 2", "=INDEX(A2:D7,3,2)"),
 ("INDEX/MATCH exact", '=INDEX(A2:A7,MATCH("Sara",B2:B7,0))'),
 ("INDEX out of range", "=INDEX(A2:D7,9,2)"),
 ("INDEX row 0 col 2 sum", "=SUM(INDEX(A2:D7,0,4))"),
 ("two-way INDEX/MATCH/MATCH", '=INDEX(F11:G13,MATCH("GIZ",E11:E13,0),MATCH("Q2",F10:G10,0))'),
 ("XLOOKUP exact", "=XLOOKUP(102,A2:A7,B2:B7)"),
 ("XLOOKUP not found default", "=XLOOKUP(999,A2:A7,B2:B7)"),
 ("XLOOKUP if_not_found", '=XLOOKUP(999,A2:A7,B2:B7,"not found")'),
 ("XLOOKUP lookup left (id from name)", '=XLOOKUP("Sara",B2:B7,A2:A7)'),
 ("XLOOKUP duplicate first", '=XLOOKUP("Omar",B2:B7,C2:C7)'),
 ("XLOOKUP dup last mode -1", '=XLOOKUP("Omar",B2:B7,C2:C7,"nf",0,-1)'),
 ("XLOOKUP approx next smaller 7500", "=XLOOKUP(I4,A10:A13,B10:B13,0,-1)"),
 ("XLOOKUP next smaller UNSORTED", "=XLOOKUP(I4,A16:A19,B16:B19,0,-1)"),
 ("XLOOKUP approx next larger 7500", "=XLOOKUP(I4,A10:A13,B10:B13,0,1)"),
 ("XLOOKUP wildcard match_mode 2", '=XLOOKUP("Om*",B2:B7,C2:C7,"nf",2)'),
 ("XLOOKUP wildcard no mode 2", '=XLOOKUP("Om*",B2:B7,C2:C7,"nf")'),
 ("XLOOKUP returns two columns sum", "=SUM(XLOOKUP(102,A2:A7,C2:D7))"),
 ("XLOOKUP text key vs number", '=XLOOKUP("102",A2:A7,B2:B7,"nf")'),
 ("XLOOKUP different size arrays", "=XLOOKUP(102,A2:A7,B2:B6)"),
 ("XMATCH exact", "=XMATCH(103,A2:A7)"),
 ("XMATCH next smaller", "=XMATCH(I4,A10:A13,-1)"),
]
for i, (n, f) in enumerate(cases, 30):
    ws.cell(i, 14, n); ws.cell(i, 15, X(f))
p = "/downloads/dabi/x11/data/core11.xlsx"; wb.save(p)
r = calc(p).active
for i, (n, f) in enumerate(cases, 30):
    print(f"{n} | {f} -> {r.cell(i,15).value!r}")
