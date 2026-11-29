# Lesson 8 core run: serials, WEEKDAY types, Egypt weekend, NETWORKDAYS, WORKDAY, EOMONTH, EDATE
import datetime, openpyxl
from common import calc
wb = openpyxl.Workbook(); ws = wb.active
d = datetime.date(2026, 11, 29)          # a Sunday by Python
ws["A1"] = d
cases = [
 ("serial", "=A1*1"),
 ("weekday t1", "=WEEKDAY(A1)"),
 ("weekday t2", "=WEEKDAY(A1,2)"),
 ("weekday t11", "=WEEKDAY(A1,11)"),
 ("weekday t16", "=WEEKDAY(A1,16)"),
 ("weekday t17", "=WEEKDAY(A1,17)"),
 ("day-name TEXT", '=TEXT(A1,"dddd")'),
 ("year/month/day", "=YEAR(A1)*10000+MONTH(A1)*100+DAY(A1)"),
 ("DATE build", "=DATE(2026,11,29)*1"),
 ("DATE month 13", "=DATE(2026,13,1)*1"),
 ("time half day", "=A1+0.5-A1"),
 ("INT of dt", "=INT(A1+0.75)-A1"),
 ("NETWORKDAYS Nov", "=NETWORKDAYS(DATE(2026,11,1),DATE(2026,11,30))"),
 ("NETWORKDAYS.INTL 7 Nov", "=NETWORKDAYS.INTL(DATE(2026,11,1),DATE(2026,11,30),7)"),
 ("NETWORKDAYS.INTL str Nov", '=NETWORKDAYS.INTL(DATE(2026,11,1),DATE(2026,11,30),"0000110")'),
 ("NETWORKDAYS same day", "=NETWORKDAYS(DATE(2026,11,30),DATE(2026,11,30))"),
 ("NETWORKDAYS reversed", "=NETWORKDAYS(DATE(2026,11,30),DATE(2026,11,1))"),
 ("subtract days", "=DATE(2026,11,30)-DATE(2026,11,1)"),
 ("WORKDAY+10 from Sun", "=WORKDAY(A1,10)-A1"),
 ("WORKDAY.INTL 7 +10", "=WORKDAY.INTL(A1,10,7)-A1"),
 ("WORKDAY.INTL str +10", '=WORKDAY.INTL(A1,10,"0000110")-A1'),
 ("WORKDAY 0 on Fri", "=WORKDAY(DATE(2026,11,27),0)-DATE(2026,11,27)"),
 ("WORKDAY.INTL 0 on Fri w7", "=WORKDAY.INTL(DATE(2026,11,27),0,7)-DATE(2026,11,27)"),
 ("WORKDAY.INTL 1111111", '=WORKDAY.INTL(A1,10,"1111111")'),
 ("WORKDAY.INTL short str", '=WORKDAY.INTL(A1,10,"00001")'),
 ("WORKDAY.INTL bad char", '=WORKDAY.INTL(A1,10,"000002x")'),
 ("EOMONTH 0", "=EOMONTH(A1,0)-A1"),
 ("EOMONTH -1", "=EOMONTH(A1,-1)-A1"),
 ("month start by EOMONTH", "=EOMONTH(A1,-1)+1"),
 ("EOMONTH Feb 2028", "=DAY(EOMONTH(DATE(2028,2,1),0))"),
 ("EOMONTH Feb 2027", "=DAY(EOMONTH(DATE(2027,2,1),0))"),
 ("EDATE Jan31 +1", "=EDATE(DATE(2027,1,31),1)-DATE(2027,1,31)"),
 ("EOMONTH Jan31 +1", "=EOMONTH(DATE(2027,1,31),1)-DATE(2027,1,31)"),
 ("add 30 days Jan31", "=DATE(2027,1,31)+30-DATE(2027,1,31)"),
 ("EOMONTH months 1.9", "=EOMONTH(A1,1.9)=EOMONTH(A1,1)"),
 ("TODAY minus system", "=TODAY()"),
 ("NOW frac", "=NOW()-TODAY()"),
 ("DATEDIF D", '=DATEDIF(DATE(2026,1,15),DATE(2026,11,29),"D")'),
 ("DATEDIF M", '=DATEDIF(DATE(2026,1,15),DATE(2026,11,29),"M")'),
 ("DATEDIF Y", '=DATEDIF(DATE(2020,11,30),DATE(2026,11,29),"Y")'),
]
for i, (n, f) in enumerate(cases, start=3):
    ws.cell(i, 1, n); ws.cell(i, 2, f)
p = "/downloads/dabi/x8/data/dates_core.xlsx"; wb.save(p)
r = calc(p).active
print("python weekday of", d, d.strftime("%A"), "isoweekday", d.isoweekday())
print("python month Nov 2026 weekdays Mon-Fri:", sum(1 for k in range(1,31) if datetime.date(2026,11,k).weekday()<5),
      " Sun-Thu:", sum(1 for k in range(1,31) if datetime.date(2026,11,k).weekday() in (6,0,1,2,3)))
for i, (n, f) in enumerate(cases, start=3):
    print(f"{n:28} {f:62} -> {r.cell(i,2).value!r}")
print("system today:", datetime.date.today())
