# Lesson 10 scenario: same 24 invoices. SUMIFS/COUNTIFS/AVERAGEIFS/MAXIFS by action and tier; reconcile to control total with SUMPRODUCT.
import datetime, re, openpyxl
from common import calc
src = openpyxl.load_workbook("/downloads/dabi/x9/data/scenario9.xlsx")["invoices"]
ASOF = datetime.date(2026, 11, 29)
HOL = [datetime.date(2026, 9, 16), datetime.date(2026, 10, 21), datetime.date(2026, 11, 11)]
def is_wd(d): return d.weekday() not in (4, 5) and d not in HOL
def workday(d, n):
    while n > 0:
        d += datetime.timedelta(days=1)
        if is_wd(d): n -= 1
    return d
rows = []
for i in range(2, 26):
    inv = src.cell(i, 2).value; inv = inv.date() if hasattr(inv, "date") else inv
    r = dict(id=src.cell(i, 1).value, inv=inv, terms=src.cell(i, 3).value, amount=src.cell(i, 4).value, tier=src.cell(i, 5).value, dispute=src.cell(i, 6).value, paid=src.cell(i, 9).value)
    r["od"] = max(0, (ASOF - workday(inv, r["terms"])).days)
    r["act"] = "legal" if r["od"] > 90 else "escalate" if r["od"] > 60 else "call" if r["od"] > 30 else "reminder" if r["od"] > 0 else "none"
    r["open"] = r["amount"] - r["paid"]
    rows.append(r)
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "invoices"
for j, h in enumerate(["id", "amount", "paid", "open_amount", "tier", "dispute", "days_overdue", "action"], 1): ws.cell(1, j, h)
for i, r in enumerate(rows, 2):
    for j, v in enumerate([r["id"], r["amount"], r["paid"], f"=B{i}-C{i}", r["tier"], r["dispute"], r["od"], r["act"]], 1): ws.cell(i, j, v)
ws["J1"] = "control_total_open"; ws["K1"] = sum(r["open"] for r in rows)
acts = ["legal", "escalate", "call", "reminder", "none"]
for k, a in enumerate(acts, 2):
    ws.cell(k, 10, a)
    ws.cell(k, 11, f'=SUMIFS($D$2:$D$25,$H$2:$H$25,J{k})')
    ws.cell(k, 12, f'=COUNTIFS($H$2:$H$25,J{k})')
    ws.cell(k, 13, f'=IFERROR(AVERAGEIFS($D$2:$D$25,$H$2:$H$25,J{k}),"none")')
    ws.cell(k, 14, f'=_xlfn.MAXIFS($D$2:$D$25,$H$2:$H$25,J{k})')
ws["K8"] = "=SUM(K2:K6)"; ws["L8"] = "=SUM(L2:L6)"; ws["K9"] = "=K8-K1"
for k, t in enumerate(["VIP", "regular", "new"], 12):
    ws.cell(k, 10, t); ws.cell(k, 11, f'=SUMIFS($D$2:$D$25,$E$2:$E$25,J{k})'); ws.cell(k, 12, f'=COUNTIF($E$2:$E$25,J{k})')
ws["K15"] = "=SUM(K12:K14)"
ws["J17"] = "late and VIP, open amount"; ws["K17"] = '=SUMIFS($D$2:$D$25,$E$2:$E$25,"VIP",$G$2:$G$25,">0")'
ws["J18"] = "late 31-90 days, open amount"; ws["K18"] = '=SUMIFS($D$2:$D$25,$G$2:$G$25,">30",$G$2:$G$25,"<=90")'
ws["J19"] = "SUMPRODUCT same as K18"; ws["K19"] = '=SUMPRODUCT(($G$2:$G$25>30)*($G$2:$G$25<=90)*$D$2:$D$25)'
ws["J20"] = "SUMPRODUCT total amount*paid? (sum of amount)"; ws["K20"] = '=SUMPRODUCT($B$2:$B$25)'
ws["J21"] = "disputes count"; ws["K21"] = '=COUNTIF($F$2:$F$25,"yes")'
ws["J22"] = "disputed open amount"; ws["K22"] = '=SUMIF($F$2:$F$25,"yes",$D$2:$D$25)'
ws["J23"] = "smallest open amount among escalate"; ws["K23"] = '=_xlfn.MINIFS($D$2:$D$25,$H$2:$H$25,"escalate")'
p = "/downloads/dabi/x10/data/scenario10.xlsx"; wb.save(p)
r_ = calc(p).active
bad = 0
def chk(label, got, exp):
    global bad
    ok = abs((got or 0) - exp) < 1e-6; bad += (not ok)
    print(f"{label:48} LO={got!r:>12} py={exp!r:>10} {'OK' if ok else 'DIFF'}")
tot = sum(r["open"] for r in rows)
for k, a in enumerate(acts, 2):
    sel = [r["open"] for r in rows if r["act"] == a]
    chk(f"{a} sum", r_.cell(k, 11).value, sum(sel)); chk(f"{a} count", r_.cell(k, 12).value, len(sel))
    av = r_.cell(k, 13).value
    print("   avg", av, "py", (sum(sel)/len(sel)) if sel else "none"); chk(f"{a} max", r_.cell(k, 14).value, max(sel) if sel else 0)
chk("sum of buckets", r_["K8"].value, tot); chk("count of buckets", r_["L8"].value, 24); chk("diff to control total", r_["K9"].value, 0)
for k, t in enumerate(["VIP", "regular", "new"], 12):
    sel = [r["open"] for r in rows if r["tier"] == t]
    chk(f"tier {t} sum", r_.cell(k, 11).value, sum(sel)); chk(f"tier {t} count", r_.cell(k, 12).value, len(sel))
chk("tiers total", r_["K15"].value, tot)
chk("late VIP", r_["K17"].value, sum(r["open"] for r in rows if r["tier"] == "VIP" and r["od"] > 0))
chk("31-90", r_["K18"].value, sum(r["open"] for r in rows if 30 < r["od"] <= 90))
chk("SUMPRODUCT 31-90", r_["K19"].value, sum(r["open"] for r in rows if 30 < r["od"] <= 90))
chk("sum amount", r_["K20"].value, sum(r["amount"] for r in rows))
chk("disputes", r_["K21"].value, sum(r["dispute"] == "yes" for r in rows))
chk("disputed open", r_["K22"].value, sum(r["open"] for r in rows if r["dispute"] == "yes"))
chk("min escalate", r_["K23"].value, min(r["open"] for r in rows if r["act"] == "escalate"))
print("control total open", tot, "| total amount", sum(r["amount"] for r in rows), "| total paid", sum(r["paid"] for r in rows), "| mismatches", bad)
