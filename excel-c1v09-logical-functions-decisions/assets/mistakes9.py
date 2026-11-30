# Lesson 9 mistakes run on the lesson scenario: wrong order in nested IF, IFERROR masking, text date compare, text numbers
import datetime, re, openpyxl
from common import calc
src = openpyxl.load_workbook("/downloads/dabi/x9/data/scenario9.xlsx")["invoices"]
def X(f): return re.sub(r'(?<![A-Za-z_.])(IFS|SWITCH|IFNA)\(', r'_xlfn.\1(', f)
wb = openpyxl.Workbook(); ws = wb.active
# days overdue copied as numbers from the real scenario (LibreOffice values)
vals = calc("/downloads/dabi/x9/data/scenario9.xlsx").active
for i in range(2, 26):
    ws.cell(i, 1, vals.cell(i, 11).value)                         # days_overdue
    ws.cell(i, 2, f'=IF(A{i}>0,"reminder",IF(A{i}>30,"call",IF(A{i}>60,"escalate",IF(A{i}>90,"legal","none"))))')   # wrong order
    ws.cell(i, 3, f'=IF(A{i}>90,"legal",IF(A{i}>60,"escalate",IF(A{i}>30,"call",IF(A{i}>0,"reminder","none"))))')   # right order
    ws.cell(i, 4, X(f'=IFS(A{i}>0,"reminder",A{i}>30,"call",A{i}>60,"escalate",A{i}>90,"legal",TRUE,"none")'))   # wrong order IFS
    ws.cell(i, 5, f'=IFERROR(A{i}/"n/a","no limit")')              # text divisor masked
    ws.cell(i, 6, f"=A{i}/0")                                       # raw error for comparison
ws["H1"] = "2026-12-01"; ws["H2"] = datetime.date(2026, 11, 29); ws["H3"] = "100"; ws["H4"] = 100
ws["J1"] = '=IF(H1>H2,"later","not later")'
ws["J2"] = '=IF(H3=H4,"equal","not equal")'
ws["J3"] = '=IF(VALUE(H3)=H4,"equal","not equal")'
ws["J4"] = '=IF(--H3=H4,"equal","not equal")'
ws["J5"] = '=IF(H3>H4,"text bigger","not bigger")'
ws["H5"] = "2026-01-01"
ws["J7"] = '=IF(H5>H2,"later","not later")'
ws["J8"] = '=IF(DATEVALUE(H5)>H2,"later","not later")'
ws["J6"] = '=IF(DATEVALUE(H1)>H2,"later","not later")'
p = "/downloads/dabi/x9/data/mistakes9.xlsx"; wb.save(p)
r = calc(p).active
wrong = sum(1 for i in range(2, 26) if r.cell(i, 2).value != r.cell(i, 3).value)
wrong_ifs = sum(1 for i in range(2, 26) if r.cell(i, 4).value != r.cell(i, 3).value)
from collections import Counter
print("wrong-order nested IF labels:", dict(Counter(r.cell(i, 2).value for i in range(2, 26))))
print("right-order labels:", dict(Counter(r.cell(i, 3).value for i in range(2, 26))))
print("rows where wrong order differs from right:", wrong, "| IFS wrong order differs:", wrong_ifs)
print("IFERROR masked text divisor: distinct results", set(r.cell(i, 5).value for i in range(2, 26)), "| raw error cell sample", r.cell(2, 6).value)
for k in range(1, 9): print("J%d" % k, ws[f"J{k}"].value, "->", r[f"J{k}"].value)
