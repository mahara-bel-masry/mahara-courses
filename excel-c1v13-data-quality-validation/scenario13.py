# Lesson 13 scenario run: 24 invoices with planted problems, quality log by formula (LibreOffice 26.8.3) vs Python.
import datetime as dt, openpyxl
from common import calc
D = dt.date
custs = ["Hana Trading", "Omar Foods", "Sara Pharma", "Nour Steel", "Adel Paper", "Mona Cables", "Karim Tools", "Dina Dairy"]
regs = ["CAI", "GIZ", "ALX", "CAI", "GIZ", "ASW", "ALX", "CAI"]
amts = [5800, 4700, 3200, 12500, 1250, 9800, 7400, 2650, 15000, 880, 6100, 4700, 23000, 1900, 3350, 8200, 5600, 4100, 4700, 10250, 760, 2200, 6900, 3950]
st = ["Open", "Paid", "Open", "Open", "Paid", "Open", "Open", "Paid"]
rows = []
for i in range(24):
    rows.append(["INV-%03d" % (i + 1), custs[i % 8], regs[i % 8], D(2026, 1 + i // 8, 3 + i), amts[i], st[i % 8]])
# planted problems
rows[6] = list(rows[5][:]); rows[6][0] = rows[5][0]                       # row 7 is a whole-row copy of row 6 (INV-006)
rows[10][0] = "INV-004"                                                    # row 11 reuses the key INV-004 with other data
rows[13][4] = "1900"                                                       # amount stored as text
rows[18][4] = "4,700"                                                      # amount with a comma as text
rows[14][3] = "2026-02-17"                                                 # date as text
rows[20][3] = D(2026, 4, 2)                                                # date outside the quarter
rows[16][5] = "Late"                                                       # status outside the list
rows[22][5] = "paid "                                                      # status: case and space
rows[2][4] = -3200                                                         # negative amount
rows[8][1] = "hana trading "                                               # same customer, different case and space
wb = openpyxl.Workbook(); ws = wb.active
ws.append(["inv", "customer", "region", "date", "amount", "status"])
for r in rows: ws.append(r)
L = 25
ws["J1"] = "Open"; ws["J2"] = "Paid"
for i, v in enumerate(["CAI", "GIZ", "ALX", "ASW"], 1): ws.cell(i, 11, v)
for r in range(2, L + 1):
    ws.cell(r, 8, f"=IF(COUNTIF($A$2:$A${L},A{r})>1,1,0)")                                   # key repeated
    ws.cell(r, 9, f"=IF(COUNTIFS($A$2:$A${L},A{r},$B$2:$B${L},B{r},$C$2:$C${L},C{r},$D$2:$D${L},D{r},$E$2:$E${L},E{r},$F$2:$F${L},F{r})>1,1,0)")  # whole row repeated
    ws.cell(r, 10 + 20, f"=IF(AND(ISNUMBER(E{r}),E{r}>0),0,1)")                                # amount number and above zero
    ws.cell(r, 31, f"=IF(AND(ISNUMBER(D{r}),D{r}>=DATE(2026,1,1),D{r}<=DATE(2026,3,31)),0,1)") # date in quarter
    ws.cell(r, 32, f"=IF(ISNUMBER(MATCH(F{r},$J$1:$J$2,0)),IF(EXACT(F{r},INDEX($J$1:$J$2,MATCH(F{r},$J$1:$J$2,0))),0,1),1)")  # status in list, exact
    ws.cell(r, 33, f"=IF(ISNUMBER(MATCH(C{r},$K$1:$K$4,0)),0,1)")                              # region in list
    ws.cell(r, 34, f"=IF(B{r}=TRIM(B{r}),0,1)")                                                # spaces around name
    ws.cell(r, 35, f"=IF(COUNTIF($A$2:$A${L},A{r})+0>=1,IF(SUMPRODUCT(--EXACT(TRIM($B$2:$B${L}),TRIM(B{r})))<SUMPRODUCT(--(TRIM($B$2:$B${L})=TRIM(B{r}))),1,0),0)")  # name differs only by case
for rr, label in [(1, "key"), (2, "whole")]: pass
p = "/tmp/scen13.xlsx"; wb.save(p); r = calc(p).active
col = {"key repeated": 8, "whole row repeated": 9, "amount": 30, "date in Q1": 31, "status": 32, "region": 33, "spaces in name": 34, "name case only": 35}
res = {k: [rows[i][0] + "@" + str(i + 2) for i in range(24) if r.cell(i + 2, c).value == 1] for k, c in col.items()}
def isnum(x): return isinstance(x, (int, float)) and not isinstance(x, bool)
keys = [x[0] for x in rows]
py = {"key repeated": [i for i in range(24) if keys.count(keys[i]) > 1],
      "whole row repeated": [i for i in range(24) if [tuple(x) for x in rows].count(tuple(rows[i])) > 1],
      "amount": [i for i in range(24) if not (isnum(rows[i][4]) and rows[i][4] > 0)],
      "date in Q1": [i for i in range(24) if not (isinstance(rows[i][3], D) and D(2026,1,1) <= rows[i][3] <= D(2026,3,31))],
      "status": [i for i in range(24) if rows[i][5] not in ("Open", "Paid")],
      "region": [i for i in range(24) if rows[i][2] not in ("CAI", "GIZ", "ALX", "ASW")],
      "spaces in name": [i for i in range(24) if rows[i][1] != rows[i][1].strip()],
      "name case only": [i for i in range(24) if any(j != i and rows[j][1].strip().casefold() == rows[i][1].strip().casefold() and rows[j][1].strip() != rows[i][1].strip() for j in range(24))]}
bad = 0
print("rows", len(rows), "columns", 6)
for k in col:
    rr = [x for x in res[k]]
    pp = [rows[i][0] + "@" + str(i + 2) for i in py[k]]
    print("LOG", k, "| violations", len(rr), "|", rr)
    if rr != pp: bad += 1; print("DIFF", k, pp)
print("DIFFS between the log formulas and Python:", bad)
tot = sum(x[4] for x in rows if isnum(x[4])); print("sum of numeric amounts before cleaning:", tot, "| text amounts:", [x[0] for x in rows if not isnum(x[4])])
seen, kept = set(), []
for x in rows:
    if tuple(x) in seen: continue
    seen.add(tuple(x)); kept.append(x)
print("whole-row remove (first copy kept): rows", len(rows), "->", len(kept), "| removed", [x for x in rows if True][6][0], "| sum after:", sum(x[4] for x in kept if isnum(x[4])), "| removed amount:", rows[6][4])
print("ids still repeated after the whole-row removal:", sorted({x[0] for x in kept if [y[0] for y in kept].count(x[0]) > 1}))
