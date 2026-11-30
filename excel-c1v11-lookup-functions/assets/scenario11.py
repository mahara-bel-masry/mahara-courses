# Lesson 11 scenario (LibreOffice 26.8.3): same 24 invoices, each gets a customer id (invented here).
# customer master by lookup (VLOOKUP, INDEX/MATCH, XLOOKUP), late-fee rate by approximate lookup on days overdue,
# three ids stored with a trailing space to show #N/A and the TRIM fix. Compared with plain Python.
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
cust = [(101, "Hana Trading", "CAI", 50000), (102, "Omar Foods", "GIZ", 20000), (103, "Sara Pharma", "ALX", 80000), (104, "Nour Steel", "CAI", 30000),
        (105, "Adel Paper", "GIZ", 45000), (106, "Mona Cables", "ASW", 25000), (107, "Karim Tools", "ALX", 60000), (108, "Dina Dairy", "CAI", 15000)]
bands = [(0, 0.00), (1, 0.01), (31, 0.02), (61, 0.03), (91, 0.05)]
def rate(od): return [r for a, r in bands if od >= a][-1]
rows = []
for i in range(2, 26):
    inv = src.cell(i, 2).value; inv = inv.date() if hasattr(inv, "date") else inv
    r = dict(id=src.cell(i, 1).value, inv=inv, terms=src.cell(i, 3).value, amount=src.cell(i, 4).value, paid=src.cell(i, 9).value)
    r["od"] = max(0, (ASOF - workday(inv, r["terms"])).days)
    r["open"] = r["amount"] - r["paid"]
    r["cust"] = 101 + ((i - 2) * 3) % 8
    r["bad"] = (i - 2) in (4, 11, 18)
    rows.append(r)
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "invoices"
heads = ["id", "customer_id", "open_amount", "days_overdue", "name_vlookup", "region_index_match", "limit_xlookup", "rate_vlookup", "fee", "key_clean", "name_clean", "rate_xlookup"]
for j, h in enumerate(heads, 1): ws.cell(1, j, h)
for k, r in enumerate(rows, 2):
    ws.cell(k, 1, r["id"]); ws.cell(k, 2, f'{r["cust"]} ' if r["bad"] else r["cust"])
    ws.cell(k, 3, r["open"]); ws.cell(k, 4, r["od"])
    ws.cell(k, 5, f'=VLOOKUP(B{k},$N$2:$Q$9,2,FALSE)')
    ws.cell(k, 6, f'=INDEX($P$2:$P$9,MATCH(B{k},$N$2:$N$9,0))')
    ws.cell(k, 7, f'=_xlfn.XLOOKUP(B{k},$N$2:$N$9,$Q$2:$Q$9,"missing")')
    ws.cell(k, 8, f'=VLOOKUP(D{k},$S$2:$T$6,2,TRUE)')
    ws.cell(k, 9, f'=C{k}*H{k}')
    ws.cell(k, 10, f'=VALUE(TRIM(B{k}))')
    ws.cell(k, 11, f'=VLOOKUP(J{k},$N$2:$Q$9,2,FALSE)')
    ws.cell(k, 12, f'=_xlfn.XLOOKUP(D{k},$S$2:$S$6,$T$2:$T$6,0,-1)')
for j, h in enumerate(["cust_id", "name", "region", "credit_limit"], 14): ws.cell(1, j, h)
for k, c in enumerate(cust, 2):
    for j, v in enumerate(c, 14): ws.cell(k, j, v)
ws["S1"] = "days_from"; ws["T1"] = "rate"
for k, (a, b) in enumerate(bands, 2): ws.cell(k, 19, a); ws.cell(k, 20, b)
ws["V1"] = "total_fee"; ws["W1"] = "=SUM(I2:I25)"
ws["V2"] = "errors in E"; ws["W2"] = "=SUMPRODUCT(--ISERROR(E2:E25))"
ws["V3"] = "errors in K"; ws["W3"] = "=SUMPRODUCT(--ISERROR(K2:K25))"
ws["V4"] = "missing in G"; ws["W4"] = '=COUNTIF(G2:G25,"missing")'
ws["V5"] = "fee with clean key"; ws["W5"] = "=SUMPRODUCT(C2:C25,L2:L25)"
p = "/downloads/dabi/x11/data/scenario11.xlsx"; wb.save(p)
r_ = calc(p).active
names = {c[0]: c for c in cust}
bad = 0
def chk(label, got, exp):
    global bad
    ok = (got == exp) if isinstance(exp, str) else abs((got or 0) - exp) < 1e-6
    bad += (not ok); print(f"{label:46} LO={got!r:>16} py={exp!r:>16} {'OK' if ok else 'DIFF'}")
for k, r in enumerate(rows, 2):
    c = names[r["cust"]]
    if r["bad"]:
        print(f"{r['id']} bad key: E={r_.cell(k,5).value!r} F={r_.cell(k,6).value!r} G={r_.cell(k,7).value!r} K={r_.cell(k,11).value!r}")
        chk(f"{r['id']} clean name", r_.cell(k, 11).value, c[1])
    else:
        chk(f"{r['id']} name", r_.cell(k, 5).value, c[1]); chk(f"{r['id']} region", r_.cell(k, 6).value, c[2]); chk(f"{r['id']} limit", r_.cell(k, 7).value, c[3])
    chk(f"{r['id']} rate vlookup", r_.cell(k, 8).value, rate(r["od"])); chk(f"{r['id']} rate xlookup", r_.cell(k, 12).value, rate(r["od"]))
tf = sum(r["open"] * rate(r["od"]) for r in rows)
chk("total fee", r_["W1"].value, tf); chk("errors in E", r_["W2"].value, 3); chk("errors in K", r_["W3"].value, 0); chk("missing in G", r_["W4"].value, 3); chk("fee clean xlookup", r_["W5"].value, tf)
print("rows", len(rows), "total open", sum(r["open"] for r in rows), "total fee", round(tf, 2), "DIFFS", bad)
