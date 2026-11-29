# Lesson 10 lab: 20 invented sales rows. Student fills the summary; solution file has the formulas; python checks each number.
import random, datetime, openpyxl
from common import calc
random.seed(110)
regions = ["CAI", "GIZ", "ALX", "ASW"]; prods = ["pen", "notebook", "folder", "stapler"]
price = {"pen": 5, "notebook": 30, "folder": 12, "stapler": 45}
rows = []
for n in range(1, 21):
    d = datetime.date(2026, 10, 1) + datetime.timedelta(days=random.randint(0, 59))
    p = random.choice(prods)
    rows.append(dict(id=f"S-{n:02d}", date=d, region=random.choice(regions), product=p, qty=random.randint(1, 20), price=price[p], returned=random.choice(["no", "no", "no", "yes"])))
for r in rows: r["amount"] = r["qty"] * r["price"]
control = sum(r["amount"] for r in rows)
def build(path, solution):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "sales"
    for j, h in enumerate(["id", "date", "region", "product", "qty", "price", "amount", "returned"], 1): ws.cell(1, j, h)
    for i, r in enumerate(rows, 2):
        for j, v in enumerate([r["id"], r["date"], r["region"], r["product"], r["qty"], r["price"], f"=E{i}*F{i}" if solution else r["amount"], r["returned"]], 1): ws.cell(i, j, v)
        ws.cell(i, 2).number_format = "yyyy-mm-dd"
    ws["J1"] = "control_total (from the system report)"; ws["K1"] = control
    ws["J3"] = "region"; ws["K3"] = "amount"; ws["L3"] = "rows"; ws["M3"] = "average"
    for k, g in enumerate(regions, 4):
        ws.cell(k, 10, g)
        if solution:
            ws.cell(k, 11, f"=SUMIFS($G$2:$G$21,$C$2:$C$21,J{k})"); ws.cell(k, 12, f"=COUNTIFS($C$2:$C$21,J{k})")
            ws.cell(k, 13, f'=IFERROR(AVERAGEIFS($G$2:$G$21,$C$2:$C$21,J{k}),"none")')
    if solution:
        ws["J9"] = "total of regions"; ws["K9"] = "=SUM(K4:K7)"; ws["J10"] = "difference to control"; ws["K10"] = "=K9-K1"
        ws["J12"] = "October amount"; ws["K12"] = '=SUMIFS($G$2:$G$21,$B$2:$B$21,">="&DATE(2026,10,1),$B$2:$B$21,"<"&DATE(2026,11,1))'
        ws["J13"] = "returned amount"; ws["K13"] = '=SUMIF($H$2:$H$21,"yes",$G$2:$G$21)'
        ws["J14"] = "largest stapler sale"; ws["K14"] = '=_xlfn.MAXIFS($G$2:$G$21,$D$2:$D$21,"stapler")'
        ws["J15"] = "smallest CAI sale"; ws["K15"] = '=_xlfn.MINIFS($G$2:$G$21,$C$2:$C$21,"CAI")'
        ws["J16"] = "SUMPRODUCT qty*price"; ws["K16"] = "=SUMPRODUCT(E2:E21,F2:F21)"
        ws["J17"] = "GIZ notebooks not returned (count)"; ws["K17"] = '=COUNTIFS($C$2:$C$21,"GIZ",$D$2:$D$21,"notebook",$H$2:$H$21,"no")'
    wb.save(path)
build("/downloads/dabi/x10/lab/lab_sales.xlsx", False); build("/downloads/dabi/x10/lab/sol_sales.xlsx", True)
r_ = calc("/downloads/dabi/x10/lab/sol_sales.xlsx").active
bad = 0
def chk(l, got, exp):
    global bad
    ok = abs((got or 0) - exp) < 1e-9; bad += (not ok); print(f"{l:34} LO={got!r:>10} py={exp!r:>10} {'OK' if ok else 'DIFF'}")
for k, g in enumerate(regions, 4):
    s = [r["amount"] for r in rows if r["region"] == g]
    chk(g + " sum", r_.cell(k, 11).value, sum(s)); chk(g + " rows", r_.cell(k, 12).value, len(s))
    chk(g + " avg", r_.cell(k, 13).value, sum(s) / len(s) if s else 0)
chk("total regions", r_["K9"].value, control); chk("diff", r_["K10"].value, 0)
chk("october", r_["K12"].value, sum(r["amount"] for r in rows if r["date"].month == 10))
chk("returned", r_["K13"].value, sum(r["amount"] for r in rows if r["returned"] == "yes"))
chk("max stapler", r_["K14"].value, max([r["amount"] for r in rows if r["product"] == "stapler"] or [0]))
chk("min CAI", r_["K15"].value, min([r["amount"] for r in rows if r["region"] == "CAI"] or [0]))
chk("sumproduct", r_["K16"].value, control)
chk("GIZ notebook not returned", r_["K17"].value, sum(1 for r in rows if r["region"] == "GIZ" and r["product"] == "notebook" and r["returned"] == "no"))
print("control", control, "rows", len(rows), "mismatch", bad)
