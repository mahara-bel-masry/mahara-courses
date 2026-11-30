# Lesson 11 lab: 20 invented sales rows, product code list, quantity bands, region list.
# Student fills price (exact lookup), name (INDEX/MATCH), discount (approximate lookup), amount, region name (XLOOKUP).
# Two rows carry a product code that is not in the list. The solution file has the formulas; python checks every number.
import random, datetime, openpyxl
from common import calc
random.seed(111)
prods = [(201, "pen", 5), (202, "notebook", 30), (203, "folder", 12), (204, "stapler", 45), (205, "marker", 8), (206, "ruler", 6)]
bands = [(1, 0.00), (10, 0.05), (20, 0.10)]
regions = [("CAI", "Cairo"), ("GIZ", "Giza"), ("ALX", "Alexandria"), ("ASW", "Aswan")]
def disc(q): return [d for a, d in bands if q >= a][-1]
pm = {p[0]: p for p in prods}
rows = []
for n in range(1, 21):
    code = random.choice([p[0] for p in prods])
    if n in (7, 15): code = 299
    rows.append(dict(id=f"S-{n:02d}", code=code, qty=random.randint(1, 30), reg=random.choice([r[0] for r in regions])))
for r in rows:
    r["known"] = r["code"] in pm
    r["price"] = pm[r["code"]][2] if r["known"] else None
    r["amount"] = round(r["qty"] * r["price"] * (1 - disc(r["qty"])), 2) if r["known"] else 0
control = round(sum(r["amount"] for r in rows), 2)
def X(f): return f.replace("XLOOKUP(", "_xlfn.XLOOKUP(")
def build(path, solution):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "sales"
    for j, h in enumerate(["id", "code", "qty", "region", "price", "name", "discount", "amount", "region_name"], 1): ws.cell(1, j, h)
    for i, r in enumerate(rows, 2):
        for j, v in enumerate([r["id"], r["code"], r["qty"], r["reg"]], 1): ws.cell(i, j, v)
        if solution:
            ws.cell(i, 5, f'=IFERROR(VLOOKUP(B{i},$K$2:$M$7,3,FALSE),0)')
            ws.cell(i, 6, f'=IFERROR(INDEX($L$2:$L$7,MATCH(B{i},$K$2:$K$7,0)),"not in list")')
            ws.cell(i, 7, f'=VLOOKUP(C{i},$O$2:$P$4,2,TRUE)')
            ws.cell(i, 8, f'=C{i}*E{i}*(1-G{i})')
            ws.cell(i, 9, X(f'=XLOOKUP(D{i},$R$2:$R$5,$S$2:$S$5,"unknown")'))
    for j, h in enumerate(["code", "name", "price"], 11): ws.cell(1, j, h)
    for k, p in enumerate(prods, 2):
        for j, v in enumerate(p, 11): ws.cell(k, j, v)
    ws["O1"] = "qty_from"; ws["P1"] = "discount"
    for k, (a, d) in enumerate(bands, 2): ws.cell(k, 15, a); ws.cell(k, 16, d)
    ws["R1"] = "region"; ws["S1"] = "region_name"
    for k, (a, b) in enumerate(regions, 2): ws.cell(k, 18, a); ws.cell(k, 19, b)
    ws["U1"] = "control_total (from the system report)"; ws["V1"] = control
    if solution:
        ws["U3"] = "total amount"; ws["V3"] = "=SUM(H2:H21)"; ws["U4"] = "difference to control"; ws["V4"] = "=V3-V1"
        ws["U5"] = "rows not in list"; ws["V5"] = '=COUNTIF(F2:F21,"not in list")'
        ws["U6"] = "rows with unknown region"; ws["V6"] = '=COUNTIF(I2:I21,"unknown")'
    wb.save(path)
build("/downloads/dabi/x11/lab/lab_lookup.xlsx", False)
sp = "/downloads/dabi/x11/lab/sol_lookup.xlsx"; build(sp, True)
r_ = calc(sp).active
bad = 0
def chk(label, got, exp):
    global bad
    ok = (got == exp) if isinstance(exp, str) else abs((got or 0) - exp) < 1e-6
    bad += (not ok); print(f"{label:34} LO={got!r:>16} py={exp!r:>16} {'OK' if ok else 'DIFF'}")
for i, r in enumerate(rows, 2):
    chk(f"{r['id']} price", r_.cell(i, 5).value, r["price"] or 0)
    chk(f"{r['id']} name", r_.cell(i, 6).value, pm[r["code"]][1] if r["known"] else "not in list")
    chk(f"{r['id']} discount", r_.cell(i, 7).value, disc(r["qty"]))
    chk(f"{r['id']} amount", r_.cell(i, 8).value, r["amount"])
    chk(f"{r['id']} region", r_.cell(i, 9).value, dict(regions)[r["reg"]])
chk("total", r_["V3"].value, control); chk("difference", r_["V4"].value, 0); chk("not in list", r_["V5"].value, 2); chk("unknown region", r_["V6"].value, 0)
print("control", control, "rows", len(rows), "DIFFS", bad)
from collections import Counter
print("by discount", sorted(Counter(disc(r["qty"]) for r in rows).items()))
print("by region", sorted(Counter(r["reg"] for r in rows).items()))
print("known rows", sum(r["known"] for r in rows), "max amount", max(r["amount"] for r in rows), [ (r["id"], r["code"], r["qty"]) for r in rows if not r["known"]])
