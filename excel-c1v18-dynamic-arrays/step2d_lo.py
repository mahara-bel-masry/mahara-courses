import sys, json; sys.path.insert(0, '/downloads/dabi/x18/assets')
from common15 import *
rows = json.load(open('/downloads/dabi/x17/run/p15rows.json'))
pr, desk = start(2021); out={}; diffs=[]
try:
    doc = desk.loadComponentFromURL("private:factory/scalc", "_blank", 0, (pv("Hidden", True),)); sh = doc.Sheets.getByIndex(0)
    def cell(c,r): return sh.getCellByPosition(c,r)
    for j,h in enumerate(["Date","Region","Product","Qty","Amount"]): cell(j,0).String=h
    for i,r in enumerate(rows):
        cell(0,i+1).String=r[0]; cell(1,i+1).String=r[1]; cell(2,i+1).String=r[2]; cell(3,i+1).Value=r[3]; cell(4,i+1).Value=r[4]
    def arr(name,f,nr,nc,col0,row0=1):
        rg=sh.getCellRangeByPosition(col0,row0,col0+nc-1,row0+nr-1); rg.setArrayFormula(f)
        res=[[cell(col0+j,row0+i).String for j in range(nc)] for i in range(nr)]
        errs=[[cell(col0+j,row0+i).getError() for j in range(nc)] for i in range(nr)]
        out[name]={"formula":f,"result":res,"errors":errs}; return res
    # a: + instead of * for North AND Ink
    n_or=[r for r in rows if r[1]=="North" or r[2]=="Ink"]; n_and=[r for r in rows if r[1]=="North" and r[2]=="Ink"]
    c=cell(20,1); c.Formula='=ROWS(FILTER(A2:E31;(B2:B31="North")+(C2:C31="Ink")))'
    out["M1_plus_instead_of_times"]={"formula":c.Formula,"rows":c.Value,"python_or":len(n_or),"python_and":len(n_and),"match":c.Value==len(n_or)}
    if c.Value!=len(n_or): diffs.append("M1")
    # b: sort index 4 vs 5 (first row)
    g=arr("M2a_sort_by_qty",'=SORT(A2:E31;4;-1)',30,5,22)
    st=sorted(rows,key=lambda r:-r[3]); out["M2a_sort_by_qty"]["python_first"]=[st[0][i] for i in range(5)]
    out["M2a_sort_by_qty"]["first_row"]=g[0]; out["M2a_sort_by_qty"]["first_row_amount_numeric"]=float(g[0][4])
    # c: sort index 6 of 5 columns
    c=cell(28,1); c.Formula='=SORT(A2:E31;6;-1)'; out["M3_sort_index_6"]={"error":c.getError(),"string":c.String}
    # d: UNIQUE with trailing space and case
    for i,n in enumerate(["Ali","Ali ","ali","Said"]): cell(30,i).String=n
    rg=sh.getCellRangeByPosition(31,0,31,3); rg.setArrayFormula('=UNIQUE(AE1:AE4)')
    out["M4_unique_space_case"]={"result":[cell(31,i).String for i in range(4)],"errors":[cell(31,i).getError() for i in range(4)]}
    c=cell(33,0); c.Formula='=COUNTA(UNIQUE(AE1:AE4))'; out["M4_unique_space_case"]["count_distinct"]=c.Value
    c=cell(33,1); c.Formula='=COUNTA(UNIQUE(TRIM(AE1:AE4)))'; out["M4_unique_space_case"]["count_after_trim"]=c.Value
    # e: LET last argument is not a calculation
    c=cell(35,0); c.Formula='=LET(x;5;y;10)'; out["M5_let_no_calc"]={"error":c.getError(),"string":c.String}
    # f: include shorter than array
    c=cell(36,0); c.Formula='=FILTER(A2:E31;B2:B30="East")'; out["M6_include_size"]={"error":c.getError(),"string":c.String}
    # g: header included in the sort
    g=arr("M7_sort_with_header",'=SORT(A1:E31;5;-1)',31,5,38)
    out["M7_sort_with_header"]["header_row_position"]=[i+1 for i,r in enumerate(g) if r[4]=="Amount"]
    out["M7_sort_with_header"]["first_row"]=g[0]
    out["M7_sort_with_header"].pop("result"); out["M7_sort_with_header"].pop("errors")
    # h: min>max RANDARRAY
    c=cell(44,0); c.Formula='=RANDARRAY(1;1;10;5)'; out["M8_randarray_min_gt_max"]={"error":c.getError(),"string":c.String}
    doc.close(True)
finally: stop(pr,desk)
out["DIFFS"]=diffs
json.dump(out,open('/downloads/dabi/x18/run/lo18d.json','w'),ensure_ascii=False,indent=1)
for k,v in out.items():
    if k!="DIFFS": print(k,{a:b for a,b in v.items() if a not in("result","errors")} if isinstance(v,dict) else v)
print(out["M4_unique_space_case"]["result"],out["M2a_sort_by_qty"]["result"][:2])
