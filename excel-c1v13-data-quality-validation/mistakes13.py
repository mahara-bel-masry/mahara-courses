# Lesson 13 mistakes run (LibreOffice 26.8.3): each mistake once, with its result.
import openpyxl, datetime as dt
from common import calc
wb = openpyxl.Workbook(); ws = wb.active
ws["A1"] = 5800; ws["A2"] = "1900"; ws["A3"] = "4,700"; ws["A4"] = 100
ws["B1"] = "=SUM(A1:A4)"; ws["B2"] = "=SUM(VALUE(A1),VALUE(A2),VALUE(A3),VALUE(A4))"; ws["B3"] = "=COUNT(A1:A4)"; ws["B4"] = "=COUNTA(A1:A4)"; ws["B5"] = "=ISNUMBER(A3)"
ws["C1"] = "2026-02-17"; ws["D1"] = '=C1>=DATE(2026,1,1)'; ws["E1"] = '=C1<=DATE(2026,3,31)'; ws["F1"] = '=ISNUMBER(C1)'; ws["G1"] = '=DATEVALUE(C1)<=DATE(2026,3,31)'
ws["H1"] = "Open"; ws["H2"] = "Paid"; ws["I1"] = "PAID"; ws["I2"] = "paid "; ws["I3"] = "Paid"
for r in (1, 2, 3):
    ws.cell(r, 10, f'=ISNUMBER(MATCH(I{r},$H$1:$H$2,0))'); ws.cell(r, 11, f'=EXACT(I{r},INDEX($H$1:$H$2,2))')
ws["L1"] = None; ws["M1"] = "=ISNUMBER(L1)"; ws["N1"] = "=ISBLANK(L1)"; ws["O1"] = '=IF(ISBLANK(L1),0,IF(ISNUMBER(L1),0,1))'; ws["P1"] = '=COUNTIF(L1:L3,"")'
ws["Q1"] = "=0.1+0.2=0.3"; ws["Q2"] = "=ROUND(0.1+0.2,2)=ROUND(0.3,2)"; ws["Q3"] = "=0.1+0.2-0.3"
ws["R1"] = "004"; ws["R2"] = 4; ws["R3"] = "4"; ws["S1"] = '=COUNTIF(R1:R3,4)'; ws["S2"] = '=COUNTIF(R1:R3,"4")'; ws["S3"] = '=COUNTIF(R1:R3,"004")'; ws["S4"] = '=SUMPRODUCT(--(R1:R3=4))'; ws["S5"] = '=SUMPRODUCT(--EXACT(R1:R3,"004"))'
ws["T1"] = "A-1"; ws["T2"] = "a-1"; ws["T3"] = "A-1*"; ws["U1"] = '=COUNTIF(T1:T3,"A-1")'; ws["U2"] = '=COUNTIF(T1:T3,"A-1*")'; ws["U3"] = '=SUMPRODUCT(--EXACT(T1:T3,"A-1"))'
ws["V1"] = "Hana"; ws["V2"] = "Hana"; ws["V3"] = "Omar"; ws["W1"] = '=SUMPRODUCT(1/COUNTIF(V1:V3,V1:V3))'; ws["W2"] = '=SUMPRODUCT(1/COUNTIF(V1:V4,V1:V4))'
ws["X1"] = "=COUNTIF(V1:V3,V1)>1"
p = "/tmp/m13.xlsx"; wb.save(p); r = calc(p).active; v = lambda c: r[c].value
print("1 SUM over 5800, '1900', '4,700', 100 ->", v("B1"), "| COUNT numbers ->", v("B3"), "| COUNTA cells ->", v("B4"), "| ISNUMBER('4,700') ->", v("B5"), "| sum after VALUE on each ->", v("B2"))
print("2 date text '2026-02-17': ISNUMBER", v("F1"), "| >= DATE(2026,1,1)", v("D1"), "| <= DATE(2026,3,31)", v("E1"), "| DATEVALUE <= DATE(2026,3,31)", v("G1"))
print("3 status 'PAID' in the list by MATCH:", v("J1"), "| 'paid ' by MATCH:", v("J2"), "| exact for 'PAID':", v("K1"), "| exact for 'paid ':", v("K2"), "| exact for 'Paid':", v("K3"))
print("4 empty cell: ISNUMBER", v("M1"), "| ISBLANK", v("N1"), "| rule that skips blank ->", v("O1"), "| COUNTIF empty text over 3 cells ->", v("P1"))
print("5 0.1+0.2=0.3 ->", v("Q1"), "| ROUND both sides ->", v("Q2"), "| 0.1+0.2-0.3 ->", v("Q3"))
print("6 key '004', 4, '4': COUNTIF(,4) ->", v("S1"), "| COUNTIF(,'4') ->", v("S2"), "| COUNTIF(,'004') ->", v("S3"), "| =4 compare ->", v("S4"), "| EXACT '004' ->", v("S5"))
print("7 A-1, a-1, A-1*: COUNTIF 'A-1' ->", v("U1"), "| COUNTIF 'A-1*' (wildcard) ->", v("U2"), "| EXACT 'A-1' ->", v("U3"))
print("8 unique count of Hana, Hana, Omar ->", v("W1"), "| with an empty fourth cell in the range ->", v("W2"))
