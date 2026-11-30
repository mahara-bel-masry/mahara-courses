# Lesson 9 core run: IF, IFS, SWITCH, AND, OR, NOT, IFERROR, IFNA behaviour on LibreOffice
import re, openpyxl
from common import calc
wb = openpyxl.Workbook(); ws = wb.active
ws["A1"] = 5; ws["A2"] = "x"; ws["A3"] = None; ws["A4"] = 100; ws["A5"] = "100"; ws["A6"] = "abc "; ws["A7"] = "ABC"
ws["B1"] = 0; ws["B2"] = '=""'
cases = [
 ("IF true", '=IF(A1>3,"big","small")'),
 ("IF no false arg, cond false", "=IF(A1>30,\"big\")"),
 ("IF no false arg, cond true", "=IF(A1>3,\"big\")"),
 ("IF false arg empty ,)", "=IF(A1>30,\"big\",)"),
 ("IF unused branch error", "=IF(TRUE,1,1/0)"),
 ("IF used branch error", "=IF(FALSE,1,1/0)"),
 ("AND evaluates all args", "=AND(FALSE,1/0=1)"),
 ("OR evaluates all args", "=OR(TRUE,1/0=1)"),
 ("AND true", "=AND(A1>1,A1<100)"),
 ("AND false", "=AND(A1>1,A1<3)"),
 ("OR true", "=OR(A1>100,A1<10)"),
 ("NOT", "=NOT(A1>100)"),
 ("AND over range w text/blank", "=AND(A1:A3>0)"),
 ("AND range with text only", '=AND(A2:A2)'),
 ("AND range numbers", "=AND(A1,A4)"),
 ("AND with 0", "=AND(A1,B1)"),
 ("OR with 0 and number", "=OR(B1,A1)"),
 ("text vs number equal", '=A4=A5'),
 ("text number > number", '=A5>A1'),
 ("blank = 0", "=A3=0"),
 ("blank = empty text", '=A3=""'),
 ("formula empty text = blank?", "=ISBLANK(B2)"),
 ("ISBLANK true", "=ISBLANK(A3)"),
 ("case a=A", '=A2="X"'),
 ("EXACT x X", '=EXACT(A2,"X")'),
 ("trailing space abc", '=A6="abc"'),
 ("TRIM trailing", '=TRIM(A6)="abc"'),
 ("case ABC=abc", '=A7="abc"'),
 ("0.1+0.2=0.3", "=(0.1+0.2)=0.3"),
 ("ROUND 0.1+0.2", "=ROUND(0.1+0.2,2)=0.3"),
 ("IFS first true", '=IFS(A1>3,"a",A1>1,"b",TRUE,"c")'),
 ("IFS order wrong", '=IFS(A1>1,"b",A1>3,"a",TRUE,"c")'),
 ("IFS none true", '=IFS(A1>30,"a",A1>10,"b")'),
 ("IFS default TRUE", '=IFS(A1>30,"a",TRUE,"default")'),
 ("IFS non-logical test", '=IFS("x","a",TRUE,"b")'),
 ("SWITCH match", '=SWITCH(2,1,"one",2,"two",3,"three")'),
 ("SWITCH default", '=SWITCH(9,1,"one",2,"two","none")'),
 ("SWITCH no match no default", '=SWITCH(9,1,"one",2,"two")'),
 ("SWITCH text case", '=SWITCH("a","A","upper","a","lower")'),
 ("SWITCH on WEEKDAY t16 Fri", '=SWITCH(WEEKDAY(DATE(2026,11,27),16),1,"Sat",7,"Fri","other")'),
 ("IFERROR ok", "=IFERROR(210/35,\"err\")"),
 ("IFERROR div0", "=IFERROR(55/0,\"err\")"),
 ("IFERROR blank/num", "=IFERROR(A3/23,\"err\")"),
 ("IFERROR hides NAME", "=IFERROR(NOSUCHFUNC(1),\"err\")"),
 ("IFERROR hides REF", "=IFERROR(#REF!,\"err\")"),
 ("IFERROR hides NA", "=IFERROR(NA(),\"err\")"),
 ("IFNA NA", '=IFNA(NA(),"not found")'),
 ("IFNA div0 passes", '=IFNA(1/0,"not found")'),
 ("IFNA NAME passes", '=IFNA(NOSUCHFUNC(1),"not found")'),
 ("nested IF 3 levels", '=IF(A1>30,"a",IF(A1>3,"b",IF(A1>1,"c","d")))'),
 ("IF returns number or text mix", '=IF(A1>3,1,"none")+1'),
 ("IF text true cond", '=IF("yes","a","b")'),
 ("IF number cond 0", '=IF(0,"a","b")'),
 ("IF number cond 2", '=IF(2,"a","b")'),
 ("IF text number cond", '=IF("1","a","b")'),
]
for i, (n, f) in enumerate(cases, start=10):
    ws.cell(i, 1, n); ws.cell(i, 2, re.sub(r'(?<![A-Za-z_.])(IFS|SWITCH|IFNA)\(', r'_xlfn.\1(', f))
p = "/downloads/dabi/x9/data/logic_core.xlsx"; wb.save(p)
r = calc(p).active
for i, (n, f) in enumerate(cases, start=10):
    print(f"{n:32} {f:55} -> {r.cell(i,2).value!r}")
