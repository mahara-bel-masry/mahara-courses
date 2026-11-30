# Lesson 9 lab: credit requests. Student file has data only; solution file has formulas.
import random, re, openpyxl
from common import calc
random.seed(108)
regions = ["CAI", "GIZ", "ALX", "ASW", "FYM", "MNF"]
rows = []
for k in range(1, 17):
    rows.append([f"CR-{k:02d}", random.choice([0, 6000, 9000, 12000, 15000, 22000]), random.choice([8000, 15000, 30000, 45000, 60000]),
                 random.choice([0, 1, 2, 4, 6]), random.choice([0, 0, 0, 1, 2, 5]), random.choice(["no", "no", "yes"]), random.choice(regions)])
FEE = {"CAI": 30, "GIZ": 30, "ALX": 55, "ASW": 120}
def X(f): return re.sub(r'(?<![A-Za-z_.])(IFS|SWITCH|IFNA)\(', r'_xlfn.\1(', f)
def build(path, sol):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "requests"
    heads = ["id", "monthly_income", "requested", "years_with_us", "late_payments", "on_hold", "region"]
    if sol: heads += ["ratio", "risk_band", "decision", "shipping_fee"]
    for j, h in enumerate(heads, 1): ws.cell(1, j, h)
    for i, r in enumerate(rows, 2):
        for j, v in enumerate(r, 1): ws.cell(i, j, v)
        if sol:
            ws.cell(i, 8, f'=IFERROR(C{i}/B{i},"no income")')
            ws.cell(i, 9, X(f'=IFS(E{i}=0,"low",E{i}<=2,"medium",TRUE,"high")'))
            ws.cell(i, 10, f'=IF(AND(E{i}=0,ISNUMBER(H{i}),H{i}<=3,D{i}>=1,NOT(F{i}="yes")),"approve",IF(OR(E{i}>=3,B{i}=0),"decline","review"))')
            ws.cell(i, 11, X(f'=SWITCH(G{i},"CAI",30,"GIZ",30,"ALX",55,"ASW",120,75)'))
    wb.save(path)
build("/downloads/dabi/x9/lab/lab_credit.xlsx", False)
build("/downloads/dabi/x9/lab/sol_credit.xlsx", True)
r_ = calc("/downloads/dabi/x9/lab/sol_credit.xlsx").active
bad = 0; dec = {}; band = {}
for i, r in enumerate(rows, 2):
    _, inc, req, yrs, late, hold, reg = r
    ratio = "no income" if inc == 0 else req / inc
    b = "low" if late == 0 else "medium" if late <= 2 else "high"
    ok_ratio = isinstance(ratio, float) and ratio <= 3
    d = "approve" if (late == 0 and ok_ratio and yrs >= 1 and hold != "yes") else "decline" if (late >= 3 or inc == 0) else "review"
    fee = FEE.get(reg, 75)
    got = [r_.cell(i, c).value for c in (8, 9, 10, 11)]
    ok = (got[0] == ratio if isinstance(ratio, str) else abs(got[0] - ratio) < 1e-9) and got[1:] == [b, d, fee]
    bad += (not ok); dec[d] = dec.get(d, 0) + 1; band[b] = band.get(b, 0) + 1
    print(r, "->", got, "OK" if ok else f"DIFF py={ratio},{b},{d},{fee}")
print("rows", len(rows), "mismatch:", bad, "| decisions:", dec, "| bands:", band)
