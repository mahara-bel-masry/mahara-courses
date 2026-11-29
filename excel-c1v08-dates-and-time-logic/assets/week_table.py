# Lesson 8: one full week, WEEKDAY types, Egypt weekend flag, plus a few extra checks
import datetime, openpyxl
from common import calc
wb = openpyxl.Workbook(); ws = wb.active
start = datetime.date(2026, 11, 22)    # Sunday
for k in range(7):
    r = k + 1
    ws.cell(r, 1, start + datetime.timedelta(days=k))
    ws.cell(r, 2, f"=WEEKDAY(A{r})"); ws.cell(r, 3, f"=WEEKDAY(A{r},2)")
    ws.cell(r, 4, f"=WEEKDAY(A{r},16)"); ws.cell(r, 5, f'=TEXT(A{r},"ddd")')
    ws.cell(r, 6, f"=NETWORKDAYS.INTL(A{r},A{r},7)")
    ws.cell(r, 7, f"=NETWORKDAYS(A{r},A{r})")
extra = [
 ("NOW=TODAY", "=NOW()=TODAY()"),
 ("INT(NOW)=TODAY", "=INT(NOW())=TODAY()"),
 ("DATE(2027,2,30) day", "=DAY(DATE(2027,2,30))"),
 ("DATE(2027,2,30) month", "=MONTH(DATE(2027,2,30))"),
 ("hours between", "=(DATE(2026,11,29)+TIME(15,30,0)-(DATE(2026,11,28)+TIME(9,0,0)))*24"),
 ("days between w/ time", "=DATE(2026,11,29)+TIME(15,30,0)-(DATE(2026,11,28)+TIME(9,0,0))"),
 ("NETWORKDAYS.INTL 11 Nov", "=NETWORKDAYS.INTL(DATE(2026,11,1),DATE(2026,11,30),11)"),
 ("NETWORKDAYS.INTL 1 Nov", "=NETWORKDAYS.INTL(DATE(2026,11,1),DATE(2026,11,30),1)"),
 ("NETWORKDAYS.INTL 1111111", '=NETWORKDAYS.INTL(DATE(2026,11,1),DATE(2026,11,30),"1111111")'),
 ("WORKDAY neg", "=WORKDAY.INTL(DATE(2026,11,29),-3,7)-DATE(2026,11,29)"),
 ("WORKDAY frac days 2.9", "=WORKDAY.INTL(DATE(2026,11,29),2.9,7)-DATE(2026,11,29)"),
 ("EOMONTH(A,0)+1 next start", "=EOMONTH(DATE(2026,11,29),0)+1-DATE(2026,12,1)"),
 ("last day of year", "=EOMONTH(DATE(2026,1,1),11)-DATE(2026,12,31)"),
 ("days in month by EOMONTH", "=DAY(EOMONTH(DATE(2026,11,29),0))"),
 ("naive 90 days late boundary", "=DATE(2026,11,29)-DATE(2026,8,31)"),
 ("TEXT with locale name", '=TEXT(DATE(2026,11,29),"mmmm")'),
]
for i, (n, f) in enumerate(extra, start=10):
    ws.cell(i, 1, n); ws.cell(i, 2, f)
for r in range(1, 8): ws.cell(r, 1).number_format = "yyyy-mm-dd"
p = "/downloads/dabi/x8/data/week_table.xlsx"; wb.save(p)
r = calc(p).active
print("date | WEEKDAY t1 | t2 | t16 | ddd | INTL7 workday(1/0) | default workday(1/0)")
for k in range(1, 8):
    d = r.cell(k, 1).value
    print(d.date() if hasattr(d, "date") else d, [r.cell(k, c).value for c in range(2, 8)])
for i, (n, f) in enumerate(extra, start=10):
    print(f"{n:30} {f:90} -> {r.cell(i,2).value!r}")
