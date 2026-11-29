# Lesson 8 mistakes run: dates stored as text, ambiguous day/month, holiday list as text
import datetime, openpyxl
from common import calc
wb = openpyxl.Workbook(); ws = wb.active
ws["A1"] = "2026-11-29"          # text, not a date
ws["A2"] = "29/11/2026"          # text, day first
ws["A3"] = "03/04/2026"          # text, ambiguous
ws["A4"] = datetime.date(2026, 11, 29)   # real date
ws["A5"] = "2026-12-01"          # text holiday
cases = [
 ("ISTEXT A1", "=ISTEXT(A1)"), ("ISNUMBER A4", "=ISNUMBER(A4)"),
 ("A1+0 (text iso)", "=A1+0"),
 ("WORKDAY(A1,5) text iso", "=WORKDAY(A1,5)"),
 ("WORKDAY(A2,5) text dmy", "=WORKDAY(A2,5)"),
 ("DATEVALUE(A2)", "=DATEVALUE(A2)"),
 ("DATEVALUE(A3) month", "=MONTH(DATEVALUE(A3))"),
 ("DATEVALUE(A3) day", "=DAY(DATEVALUE(A3))"),
 ("DATE from parts of A2", "=DATE(VALUE(RIGHT(A2,4)),VALUE(MID(A2,4,2)),VALUE(LEFT(A2,2)))"),
 ("A2 as real date serial check", "=DATE(VALUE(RIGHT(A2,4)),VALUE(MID(A2,4,2)),VALUE(LEFT(A2,2)))-A4"),
 ("NETWORKDAYS text end", "=NETWORKDAYS(A4,A1)"),
 ("NETWORKDAYS holiday text", "=NETWORKDAYS.INTL(DATE(2026,11,29),DATE(2026,12,3),7,A5)"),
 ("NETWORKDAYS no holiday", "=NETWORKDAYS.INTL(DATE(2026,11,29),DATE(2026,12,3),7)"),
 ("NETWORKDAYS holiday real", "=NETWORKDAYS.INTL(DATE(2026,11,29),DATE(2026,12,3),7,DATE(2026,12,1))"),
 ("WORKDAY holiday on Sun-Thu day", "=WORKDAY.INTL(DATE(2026,11,29),2,7,DATE(2026,12,1))-DATE(2026,11,29)"),
 ("WORKDAY no holiday", "=WORKDAY.INTL(DATE(2026,11,29),2,7)-DATE(2026,11,29)"),
 ("holiday that is a Friday ignored", "=NETWORKDAYS.INTL(DATE(2026,11,29),DATE(2026,12,6),7)-NETWORKDAYS.INTL(DATE(2026,11,29),DATE(2026,12,6),7,DATE(2026,12,4))"),
 ("default WORKDAY lands on Fri?", "=WEEKDAY(WORKDAY(DATE(2026,11,26),1),16)"),
 ("default lands Fri value", "=WORKDAY(DATE(2026,11,26),1)-DATE(2026,11,26)"),
 ("INTL7 skips Fri", "=WORKDAY.INTL(DATE(2026,11,26),1,7)-DATE(2026,11,26)"),
 ("NOW in NETWORKDAYS", "=NETWORKDAYS(DATE(2026,11,29),NOW())"),
 ("TEXT yyyy-mm", '=TEXT(A4,"yyyy-mm")'),
 ("TEXT dd/mm/yyyy", '=TEXT(A4,"dd/mm/yyyy")'),
]
for i, (n, f) in enumerate(cases, start=8):
    ws.cell(i, 1, n); ws.cell(i, 2, f)
p = "/downloads/dabi/x8/data/text_dates.xlsx"; wb.save(p)
r = calc(p).active
for i, (n, f) in enumerate(cases, start=8):
    print(f"{n:34} {f:75} -> {r.cell(i,2).value!r}")
