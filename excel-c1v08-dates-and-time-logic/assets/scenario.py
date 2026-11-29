# Lesson 8 scenario: invoices, due date in working days (Fri-Sat weekend), aging buckets as of a fixed date
import datetime, random, openpyxl
from common import calc
random.seed(8)
ASOF = datetime.date(2026, 11, 29)
HOL = [datetime.date(2026, 9, 16), datetime.date(2026, 10, 21), datetime.date(2026, 11, 11)]  # SAMPLE dates, not official holidays
rows = []
for k in range(1, 25):
    inv = datetime.date(2026, 6, 1) + datetime.timedelta(days=random.randint(0, 175))
    rows.append((f"INV-{k:03d}", inv, random.choice([15, 30, 45, 60]), random.choice([1200, 2450, 3100, 5800, 9400, 760])))
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "invoices"
for j, h in enumerate(["id", "invoice_date", "terms_workdays", "amount", "due_date", "days_overdue", "bucket_index", "bucket", "month_end", "eom_plus_15", "weekend_flag"], start=1): ws.cell(1, j, h)
ws["L1"] = "as_of"; ws["M1"] = ASOF
for i, h in enumerate(HOL): ws.cell(1 + i, 15, h)           # O1:O3
labels = '"not due","1-30","31-60","61-90","91+"'
for i, (a, b, c, d) in enumerate(rows, start=2):
    for j, v in enumerate([a, b, c, d,
      f"=WORKDAY.INTL(B{i},C{i},7,$O$1:$O$3)",
      f"=MAX(0,$M$1-E{i})",
      f"=(F{i}>0)+(F{i}>30)+(F{i}>60)+(F{i}>90)",
      f"=CHOOSE(G{i}+1,{labels})",
      f"=EOMONTH(B{i},0)", f"=EOMONTH(B{i},0)+15", f"=(WEEKDAY(E{i},16)=1)+(WEEKDAY(E{i},16)=7)"], start=1): ws.cell(i, j, v)
for col in "EIJ":
    for i in range(2, 26): ws[f"{col}{i}"].number_format = "yyyy-mm-dd"
for c_ in ("B", "M", "O"):
    for i in range(1, 26): ws[f"{c_}{i}"].number_format = "yyyy-mm-dd"
p = "/downloads/dabi/x8/data/scenario.xlsx"; wb.save(p)
r = calc(p).active

def is_wd(d): return d.weekday() not in (4, 5) and d not in HOL     # Fri=4, Sat=5
def workday(d, n):
    while n > 0:
        d += datetime.timedelta(days=1)
        if is_wd(d): n -= 1
    return d
def eom(d):
    nm = (d.replace(day=28) + datetime.timedelta(days=4)).replace(day=1)
    return nm - datetime.timedelta(days=1)
bad = 0; counts = {}; tot = {}
for i, (a, b, c, d) in enumerate(rows, start=2):
    due = workday(b, c); od = max(0, (ASOF - due).days)
    idx = (od > 0) + (od > 30) + (od > 60) + (od > 90)
    lo_due = r.cell(i, 5).value.date() if hasattr(r.cell(i, 5).value, "date") else r.cell(i, 5).value
    ok = (lo_due == due and r.cell(i, 6).value == od and r.cell(i, 7).value == idx
          and r.cell(i, 9).value.date() == eom(b) and r.cell(i, 10).value.date() == eom(b) + datetime.timedelta(days=15))
    bad += (not ok)
    lab = ["not due", "1-30", "31-60", "61-90", "91+"][idx]
    counts[lab] = counts.get(lab, 0) + 1; tot[lab] = tot.get(lab, 0) + d
    print(a, b, c, "due", lo_due, "overdue", r.cell(i, 6).value, r.cell(i, 8).value, "OK" if ok else f"DIFF py={due},{od},{idx}", "| due weekday", lo_due.strftime("%a"))
print("weekend_flag sum in sheet (Fri/Sat due dates):", sum(r.cell(i, 11).value for i in range(2, 26)))
print("rows", len(rows), "mismatch LO vs independent python:", bad)
print("counts by bucket (python):", counts, "sum", sum(counts.values()))
print("amount by bucket (python):", tot, "total", sum(tot.values()), "sheet total", sum(x[3] for x in rows))
# how many due dates land on Fri or Sat (should be 0), and with default weekend WORKDAY how many would
import itertools
fs = sum(1 for x in rows if workday(x[1], x[2]).weekday() in (4, 5))
def wd_default(d, n):
    while n > 0:
        d += datetime.timedelta(days=1)
        if d.weekday() < 5 and d not in HOL: n -= 1
    return d
dflt_on_fri = sum(1 for x in rows if wd_default(x[1], x[2]).weekday() == 4)
diff_due = sum(1 for x in rows if wd_default(x[1], x[2]) != workday(x[1], x[2]))
print("due on Fri/Sat with Egypt rule:", fs, "| default-weekend due dates that land on a Friday:", dflt_on_fri, "| default vs Egypt different due dates:", diff_due)
