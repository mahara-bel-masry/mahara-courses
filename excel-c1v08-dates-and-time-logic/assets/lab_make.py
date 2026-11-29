# Lesson 8 lab: supplier deliveries. Student file has data only; solution file has the formulas.
import datetime, random, openpyxl
from common import calc
random.seed(88)
HOL = [datetime.date(2026, 10, 21), datetime.date(2026, 11, 11)]    # SAMPLE dates, not official holidays
D = datetime.date
rows = []
for k in range(1, 15):
    o = D(2026, 9, 20) + datetime.timedelta(days=random.randint(0, 50))
    lead = random.choice([3, 5, 7, 10])
    rows.append([f"PO-{k:02d}", o, lead, None])
def is_wd(d): return d.weekday() not in (4, 5) and d not in HOL
def workday(d, n):
    while n > 0:
        d += datetime.timedelta(days=1)
        if is_wd(d): n -= 1
    return d
for r in rows:
    p = workday(r[1], r[2])
    r[3] = p + datetime.timedelta(days=random.choice([-1, 0, 0, 1, 2, 3, 5, 8]))
def build(path, with_formulas):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "deliveries"
    heads = ["po", "order_date", "lead_workdays", "delivered_date"]
    if with_formulas: heads += ["promise_date", "late_workdays", "month_end", "is_late"]
    for j, h in enumerate(heads, 1): ws.cell(1, j, h)
    for i, r in enumerate(rows, 2):
        for j, v in enumerate(r, 1): ws.cell(i, j, v)
        if with_formulas:
            ws.cell(i, 5, f"=WORKDAY.INTL(B{i},C{i},7,$H$2:$H$3)")
            ws.cell(i, 6, f"=MAX(0,NETWORKDAYS.INTL(E{i}+1,D{i},7,$H$2:$H$3))")
            ws.cell(i, 7, f"=EOMONTH(D{i},0)")
            ws.cell(i, 8 + 0, ws.cell(i, 8).value)
    ws["H1"] = "holidays (sample)"
    for i, h in enumerate(HOL, 2): ws.cell(i, 8, h)
    if with_formulas:
        # keep is_late in column I because H holds the holiday list
        ws["I1"] = "is_late"
        for i in range(2, 16): ws.cell(i, 9, f"=--(F{i}>0)")
        ws["H1"] = "holidays (sample)"
    for col in "BDEGH":
        for i in range(1, 17): ws[f"{col}{i}"].number_format = "yyyy-mm-dd"
    wb.save(path)
build("/downloads/dabi/x8/lab/lab_deliveries.xlsx", False)
build("/downloads/dabi/x8/lab/sol_deliveries.xlsx", True)
r = calc("/downloads/dabi/x8/lab/sol_deliveries.xlsx").active
bad = 0; late = 0; tot = 0
for i, row in enumerate(rows, 2):
    prom = workday(row[1], row[2])
    lw = 0; d = prom
    while d < row[3]:
        d += datetime.timedelta(days=1)
        if is_wd(d): lw += 1
    lo_p = r.cell(i, 5).value; lo_p = lo_p.date() if hasattr(lo_p, "date") else D(1899, 12, 30) + datetime.timedelta(days=lo_p)
    ok = lo_p == prom and r.cell(i, 6).value == lw and r.cell(i, 9).value == (1 if lw > 0 else 0)
    bad += (not ok); late += (lw > 0); tot += lw
    print(row[0], row[1], row[2], "promise", lo_p, "delivered", row[3], "late_workdays", r.cell(i, 6).value, "py", lw, "OK" if ok else "DIFF")
print("rows", len(rows), "mismatch:", bad, "| late POs:", late, "| total late workdays:", tot)
print("sheet late count (SUM of is_late via python read):", sum(r.cell(i, 9).value for i in range(2, 16)))
