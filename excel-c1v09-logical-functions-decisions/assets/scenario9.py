# Lesson 9 scenario: same 24 invoices as lesson 8, plus invented customer fields. Actions by IFS and by nested IF, priority by AND/OR/NOT, payment label by SWITCH, ratio by IFERROR.
import datetime, random, re, openpyxl
from common import calc
random.seed(9)
src = openpyxl.load_workbook("/downloads/dabi/x8/data/scenario.xlsx")["invoices"]
ASOF = datetime.date(2026, 11, 29)
HOL = [datetime.date(2026, 9, 16), datetime.date(2026, 10, 21), datetime.date(2026, 11, 11)]   # SAMPLE dates
rows = []
for i in range(2, 26):
    inv = src.cell(i, 2).value; inv = inv.date() if hasattr(inv, "date") else inv
    rows.append(dict(id=src.cell(i, 1).value, inv=inv, terms=src.cell(i, 3).value, amount=src.cell(i, 4).value,
                     tier=random.choice(["VIP", "regular", "regular", "new"]),
                     dispute=random.choice(["yes", "no", "no", "no", "no"]),
                     code=random.choice(["T", "C", "Q", "T", "T", "X"]),
                     limit=random.choice([0, 20000, 50000, 100000])))
    rows[-1]["paid"] = random.choice([0, 0, rows[-1]["amount"] // 2])
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "invoices"
heads = ["id", "invoice_date", "terms", "amount", "tier", "dispute", "pay_code", "credit_limit", "paid", "due_date", "days_overdue",
         "action_ifs", "action_if", "same", "priority", "pay_label", "used_of_limit"]
for j, h in enumerate(heads, 1): ws.cell(1, j, h)
ws["S1"] = "as_of"; ws["T1"] = ASOF
for k, h in enumerate(HOL, 1): ws.cell(k, 22, h)       # V1:V3
def X(f): return re.sub(r'(?<![A-Za-z_.])(IFS|SWITCH|IFNA)\(', r'_xlfn.\1(', f)
for i, r in enumerate(rows, 2):
    vals = [r["id"], r["inv"], r["terms"], r["amount"], r["tier"], r["dispute"], r["code"], r["limit"], r["paid"],
      f"=WORKDAY.INTL(B{i},C{i},7,$V$1:$V$3)",
      f"=MAX(0,$T$1-J{i})",
      X(f'=IFS(K{i}>90,"legal",K{i}>60,"escalate",K{i}>30,"call",K{i}>0,"reminder",TRUE,"none")'),
      f'=IF(K{i}>90,"legal",IF(K{i}>60,"escalate",IF(K{i}>30,"call",IF(K{i}>0,"reminder","none"))))',
      f"=L{i}=M{i}",
      f'=IF(AND(K{i}>60,D{i}>=5000,NOT(F{i}="yes")),"high",IF(OR(E{i}="VIP",F{i}="yes"),"review","normal"))',
      X(f'=SWITCH(G{i},"T","bank transfer","C","cash","Q","cheque","unknown")'),
      f'=IFERROR(I{i}/H{i},"no limit")']
    for j, v in enumerate(vals, 1): ws.cell(i, j, v)
for col in "BJT": 
    for i in range(1, 26): ws[f"{col}{i}"].number_format = "yyyy-mm-dd"
for i in range(1, 4): ws[f"V{i}"].number_format = "yyyy-mm-dd"
p = "/downloads/dabi/x9/data/scenario9.xlsx"; wb.save(p)
r_ = calc(p).active
def is_wd(d): return d.weekday() not in (4, 5) and d not in HOL
def workday(d, n):
    while n > 0:
        d += datetime.timedelta(days=1)
        if is_wd(d): n -= 1
    return d
bad = 0; cnt = {}; pri = {}; pay = {}; nolimit = 0
for i, r in enumerate(rows, 2):
    due = workday(r["inv"], r["terms"]); od = max(0, (ASOF - due).days)
    act = "legal" if od > 90 else "escalate" if od > 60 else "call" if od > 30 else "reminder" if od > 0 else "none"
    prio = "high" if (od > 60 and r["amount"] >= 5000 and r["dispute"] != "yes") else "review" if (r["tier"] == "VIP" or r["dispute"] == "yes") else "normal"
    lab = {"T": "bank transfer", "C": "cash", "Q": "cheque"}.get(r["code"], "unknown")
    ratio = "no limit" if r["limit"] == 0 else r["paid"] / r["limit"]
    got = [r_.cell(i, c).value for c in (11, 12, 13, 14, 15, 16, 17)]
    ok = got[0] == od and got[1] == act and got[2] == act and got[3] is True and got[4] == prio and got[5] == lab and (got[6] == ratio if isinstance(ratio, str) else abs(got[6] - ratio) < 1e-9)
    bad += (not ok)
    cnt[act] = cnt.get(act, 0) + 1; pri[prio] = pri.get(prio, 0) + 1; pay[lab] = pay.get(lab, 0) + 1; nolimit += (r["limit"] == 0)
    print(r["id"], r["tier"], r["dispute"], r["code"], r["limit"], r["paid"], "od", od, act, prio, lab, got[6], "OK" if ok else f"DIFF {got}")
print("rows", len(rows), "mismatch LO vs independent python:", bad)
print("actions:", cnt, "| priority:", pri, "| pay labels:", pay, "| rows with limit 0 (IFERROR text):", nolimit)
print("same-column TRUE count in sheet:", sum(1 for i in range(2, 26) if r_.cell(i, 14).value is True))
