# Lesson 8 scenario 2: month-end statement. EOMONTH groups invoices; net EOM+15 may land on Fri/Sat; roll forward to next workday
import datetime, openpyxl
from common import calc
src = openpyxl.load_workbook("/downloads/dabi/x8/data/scenario.xlsx")["invoices"]
HOL = [datetime.date(2026, 9, 16), datetime.date(2026, 10, 21), datetime.date(2026, 11, 11)]
wb = openpyxl.Workbook(); ws = wb.active
for j, h in enumerate(["id", "invoice_date", "amount", "month_end", "eom_plus_15", "next_workday", "wd_of_eom15", "moved"], 1): ws.cell(1, j, h)
for i in range(2, 26):
    ws.cell(i, 1, src.cell(i, 1).value); ws.cell(i, 2, src.cell(i, 2).value); ws.cell(i, 3, src.cell(i, 4).value)
    ws.cell(i, 4, f"=EOMONTH(B{i},0)"); ws.cell(i, 5, f"=D{i}+15")
    ws.cell(i, 6, f"=WORKDAY.INTL(E{i}-1,1,7,$K$1:$K$3)")
    ws.cell(i, 7, f"=WEEKDAY(E{i},16)"); ws.cell(i, 8, f"=--(F{i}<>E{i})")
for k, h in enumerate(HOL, 1): ws.cell(k, 11, h)
p = "/downloads/dabi/x8/data/month_end.xlsx"; wb.save(p)
r = calc(p).active
def ser(v): return v if isinstance(v, int) else int(v)
base = datetime.date(1899, 12, 30)
by = {}; moved = 0; onfs = 0
for i in range(2, 26):
    inv = src.cell(i, 2).value.date() if hasattr(src.cell(i, 2).value, "date") else src.cell(i, 2).value
    nm = (inv.replace(day=28) + datetime.timedelta(days=4)).replace(day=1)
    eom = nm - datetime.timedelta(days=1)
    e15 = eom + datetime.timedelta(days=15)
    nw = e15
    while nw.weekday() in (4, 5) or nw in HOL: nw += datetime.timedelta(days=1)
    lo_e = base + datetime.timedelta(days=ser(r.cell(i, 5).value)); lo_n = base + datetime.timedelta(days=ser(r.cell(i, 6).value))
    assert lo_e == e15 and lo_n == nw, (i, lo_e, e15, lo_n, nw)
    assert r.cell(i, 4).value is not None
    by.setdefault(eom, [0, 0]); by[eom][0] += 1; by[eom][1] += src.cell(i, 4).value
    onfs += e15.weekday() in (4, 5); moved += (nw != e15)
    print(src.cell(i,1).value, inv, "eom", eom, "eom+15", e15, e15.strftime("%a"), "->", nw, nw.strftime("%a"), "moved" if nw != e15 else "")
print("per month-end (count, amount):")
for k in sorted(by): print(k, by[k])
print("total", sum(v[0] for v in by.values()), sum(v[1] for v in by.values()), "| eom+15 on Fri/Sat:", onfs, "| moved by roll-forward:", moved, "| sheet moved sum:", sum(r.cell(i, 8).value for i in range(2, 26)))
