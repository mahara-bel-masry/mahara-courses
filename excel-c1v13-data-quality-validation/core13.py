# Lesson 13 core run (LibreOffice 26.8.3 + Python 3.10.12): duplicates and validation checks by formula. Invented data.
import datetime as dt, openpyxl
from common import calc
D = dt.date
rows = [  # inv, customer, region, date, amount, status
 ("INV-001", "Hana Trading", "CAI", D(2026,1,5), 5800, "Open"),
 ("INV-002", "Omar Foods", "GIZ", D(2026,1,6), 4700, "Paid"),
 ("INV-003", "Sara Pharma", "ALX", D(2026,1,9), 3200, "Open"),
 ("INV-004", "Nour Steel", "CAI", D(2026,1,12), 12500, "Open"),
 ("INV-004", "Nour Steel", "CAI", D(2026,1,12), 12500, "Open"),     # whole-row duplicate
 ("INV-006", "Adel Paper", "GIZ", D(2026,1,15), 1250, "Paid"),
 ("INV-007", "Mona Cables", "ASW", D(2026,1,20), 9800, "Open"),
 ("INV-008", "hana trading", "CAI", D(2026,2,2), 2650, "Open"),     # same name, different case
 ("INV-009", "Hana Trading ", "CAI", D(2026,2,3), 15000, "Open"),   # trailing space
 ("INV-010", "Omar Foods", "GIZ", D(2026,2,6), 880, "Late"),         # status not in list
 ("INV-011", "Sara Pharma", "ALX", D(2026,2,8), 6100.5, "Open"),     # decimal amount
 ("INV-012", "Nour Steel", "CAI", D(2026,2,9), -4700, "Open"),       # negative
 ("INV-013", "Adel Paper", "GIZ", D(2026,4,15), 23000, "Open"),      # date outside Q1
 ("INV-014", "Mona Cables", "ASW", D(2026,2,16), "1900", "Paid"),    # amount stored as text
 ("INV-15", "Karim Tools", "ALX", D(2026,2,17), 3350, "Open"),       # short id
 ("INV-016", "Dina Dairy", "CAI", "2026-02-18", 8200, "Open"),       # date as text
 ("INV-017", "Dina Dairy", "Cairo", D(2026,3,19), 5600, "Open"),     # region not in list
 ("INV-018", "Omar Foods", "GIZ", D(2026,3,20), 4100, "Paid"),
 ("INV-019", "Sara Pharma", "ALX", D(2026,3,21), 4700, "Open"),
 ("INV-020", "Nour Steel", "CAI", D(2026,3,22), 10250, "Paid"),
]
wb = openpyxl.Workbook(); ws = wb.active
ws.append(["inv", "customer", "region", "date", "amount", "status"])
for r in rows: ws.append(list(r))
N = len(rows); last = N + 1
for i, v in enumerate(["Open", "Paid"], 1): ws.cell(i, 10, v)           # status list J1:J2
for i, v in enumerate(["CAI", "GIZ", "ALX", "ASW"], 1): ws.cell(i, 11, v)  # region list K1:K4
for r in range(2, last + 1):
    ws.cell(r, 8, f"=COUNTIF($A$2:$A${last},A{r})")                       # H key count
    ws.cell(r, 9, f"=COUNTIFS($A$2:$A${last},A{r},$B$2:$B${last},B{r},$C$2:$C${last},C{r},$D$2:$D${last},D{r},$E$2:$E${last},E{r},$F$2:$F${last},F{r})")  # I whole row count
    ws.cell(r, 12, f"=COUNTIF($B$2:$B${last},B{r})")                      # L name count
    ws.cell(r, 13, f"=SUMPRODUCT(--(TRIM($B$2:$B${last})=TRIM(B{r})))")   # M name count after TRIM (case-insensitive compare in LO)
    ws.cell(r, 14, f"=SUMPRODUCT(--EXACT(TRIM($B$2:$B${last}),TRIM(B{r})))")  # N name count, TRIM and case-sensitive
    # validation checks: 1 = violates
    ws.cell(r, 15, f"=IF(AND(ISNUMBER(E{r}),E{r}=INT(E{r}),E{r}>0),0,1)")   # whole number > 0
    ws.cell(r, 16, f"=IF(AND(ISNUMBER(E{r}),E{r}>0),0,1)")                 # decimal > 0
    ws.cell(r, 17, f"=IF(ISNUMBER(MATCH(F{r},$J$1:$J$2,0)),0,1)")          # list status
    ws.cell(r, 18, f"=IF(ISNUMBER(MATCH(C{r},$K$1:$K$4,0)),0,1)")          # list region
    ws.cell(r, 19, f"=IF(AND(ISNUMBER(D{r}),D{r}>=DATE(2026,1,1),D{r}<=DATE(2026,3,31)),0,1)")  # date window
    ws.cell(r, 20, f"=IF(LEN(A{r})=7,0,1)")                                # text length 7
    ws.cell(r, 21, f"=IF(AND(LEFT(A{r},4)=\"INV-\",COUNTIF($A$2:$A${last},A{r})=1),0,1)")  # custom: prefix and unique
ws["W1"] = f"=SUMPRODUCT(1/COUNTIF(A2:A{last},A2:A{last}))"             # unique ids
ws["W2"] = f"=SUMPRODUCT(1/COUNTIFS(A2:A{last},A2:A{last},B2:B{last},B2:B{last},C2:C{last},C2:C{last},D2:D{last},D2:D{last},E2:E{last},E2:E{last},F2:F{last},F2:F{last}))"
ws["W3"] = "=COUNTIF(E2:E21,1000)"; ws["X3"] = "=SUMPRODUCT(--(ROUND(E2:E21,0)=1000))"
ws["Z1"] = 1000.004; ws["Z2"] = 1000; ws["Z1"].number_format = "0"; ws["Z2"].number_format = "0"
ws["Z3"] = "=COUNTIF(Z1:Z2,1000)"; ws["Z4"] = "=SUMPRODUCT(--(ROUND(Z1:Z2,0)=1000))"; ws["Z5"] = "=TEXT(Z1,\"0\")=TEXT(Z2,\"0\")"; ws["Z6"] = "=Z1=Z2"
p = "/tmp/core13.xlsx"; wb.save(p); r = calc(p).active
g = lambda col: [r.cell(i, col).value for i in range(2, last + 1)]
print("rows", N)
print("key count H (COUNTIF on invoice id):", g(8)); print("ids with count above 1:", [rows[i][0] for i, v in enumerate(g(8)) if v > 1])
print("whole-row count I:", g(9)); print("rows in a whole-row duplicate:", [rows[i][0] for i, v in enumerate(g(9)) if v > 1])
print("unique ids by SUMPRODUCT:", round(r["W1"].value, 6), "| unique whole rows:", round(r["W2"].value, 6), "| python ids:", len({x[0] for x in rows}), "whole rows:", len({tuple(x) for x in rows}))
print("name counts plain COUNTIF L:", g(12)); print("after TRIM compare M:", g(13)); print("TRIM + EXACT N:", g(14))
names = [x[1] for x in rows]
print("python: Hana Trading exact:", names.count("Hana Trading"), "| casefold+strip:", sum(1 for n in names if n.strip().casefold() == "hana trading"))
names_viol = {"whole>0": 15, "decimal>0": 16, "status list": 17, "region list": 18, "date Q1": 19, "length 7": 20, "custom": 21}
for k, col in names_viol.items():
    v = g(col); print("violations", k, ":", sum(v), [rows[i][0] for i, x in enumerate(v) if x])
# python version of the same checks
def isnum(x): return isinstance(x, (int, float)) and not isinstance(x, bool)
py = {"whole>0": [i for i, x in enumerate(rows) if not (isnum(x[4]) and x[4] == int(x[4]) and x[4] > 0)],
      "decimal>0": [i for i, x in enumerate(rows) if not (isnum(x[4]) and x[4] > 0)],
      "status list": [i for i, x in enumerate(rows) if x[5] not in ("Open", "Paid")],
      "region list": [i for i, x in enumerate(rows) if x[2] not in ("CAI", "GIZ", "ALX", "ASW")],
      "date Q1": [i for i, x in enumerate(rows) if not (isinstance(x[3], D) and D(2026,1,1) <= x[3] <= D(2026,3,31))],
      "length 7": [i for i, x in enumerate(rows) if len(x[0]) != 7],
      "custom": [i for i, x in enumerate(rows) if not (x[0].startswith("INV-") and [y[0] for y in rows].count(x[0]) == 1)]}
bad = 0
for k, col in names_viol.items():
    if [i for i, x in enumerate(g(col)) if x] != py[k]: bad += 1; print("DIFF", k)
print("DIFFS between formulas and Python on the 7 checks:", bad)
print("displayed vs stored: 1000.004 shown as 1000 and 1000 -> COUNTIF(=1000):", r["Z3"].value, "| ROUND compare:", r["Z4"].value, "| TEXT compare equal:", r["Z5"].value, "| raw equal:", r["Z6"].value)
