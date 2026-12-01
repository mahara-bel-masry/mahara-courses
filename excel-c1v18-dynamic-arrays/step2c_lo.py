import sys, json; sys.path.insert(0, '/downloads/dabi/x18/assets')
from common15 import *
rows = json.load(open('/downloads/dabi/x17/run/p15rows.json'))
pr, desk = start(2020); out={}; diffs=[]
try:
    doc = desk.loadComponentFromURL("private:factory/scalc", "_blank", 0, (pv("Hidden", True),)); sh = doc.Sheets.getByIndex(0)
    def cell(c,r): return sh.getCellByPosition(c,r)
    for j,h in enumerate(["Date","Region","Product","Qty","Amount"]): cell(j,0).String=h
    for i,r in enumerate(rows):
        cell(0,i+1).String=r[0]; cell(1,i+1).String=r[1]; cell(2,i+1).String=r[2]; cell(3,i+1).Value=r[3]; cell(4,i+1).Value=r[4]
    def one(name,f,exp):
        c=cell(8,1); c.Formula=f; v=c.Value if not c.getError() else "ERR%d"%c.getError()
        ok = isinstance(v,float) and abs(v-exp)<1e-9; out[name]={"formula":f,"result":v,"python":exp,"match":ok}
        if not ok: diffs.append(name)
    tot={}
    for r in rows: tot[r[1]]=tot.get(r[1],0)+r[4]
    out["python_region_totals"]=tot
    one("S1_east_total",'=LET(r;"East";SUM(FILTER(E2:E31;B2:B31=r)))',float(tot["East"]))
    one("S2_west_total",'=LET(r;"West";SUM(FILTER(E2:E31;B2:B31=r)))',float(tot["West"]))
    one("S3_all_total",'=SUM(E2:E31)',float(sum(tot.values())))
    one("S4_north_ink_total",'=SUM(FILTER(E2:E31;(B2:B31="North")*(C2:C31="Ink")))',float(sum(r[4] for r in rows if r[1]=="North" and r[2]=="Ink")))
    one("S5_count_over_500",'=ROWS(FILTER(E2:E31;E2:E31>500))',float(len([r for r in rows if r[4]>500])))
    one("S6_east_share",'=LET(t;SUM(E2:E31);e;SUM(FILTER(E2:E31;B2:B31="East"));ROUND(e/t*100;2))',round(tot["East"]/sum(tot.values())*100,2))
    one("S7_filter_or_count",'=ROWS(FILTER(A2:E31;(B2:B31="East")+(C2:C31="Ink")))',float(len([r for r in rows if r[1]=="East" or r[2]=="Ink"])))
    # regions ordered by total desc via SORTBY(UNIQUE, SUMIF(UNIQUE))
    rg=sh.getCellRangeByPosition(10,1,10,3); rg.setArrayFormula('=SORTBY(UNIQUE(B2:B31);SUMIF(B2:B31;UNIQUE(B2:B31);E2:E31);-1)')
    got=[cell(10,1+i).String for i in range(3)]; exp=[k for k,_ in sorted(tot.items(),key=lambda kv:-kv[1])]
    out["S8_regions_by_total"]={"result":got,"python":exp,"match":got==exp}
    if got!=exp: diffs.append("S8")
    rg=sh.getCellRangeByPosition(11,1,11,3); rg.setArrayFormula('=SUMIF(B2:B31;K2:K4;E2:E31)')
    got=[cell(11,1+i).Value for i in range(3)]; out["S9_totals_next_to_regions"]={"result":got,"python":[tot[k] for k in exp],"match":got==[float(tot[k]) for k in exp]}
    if not out["S9_totals_next_to_regions"]["match"]: diffs.append("S9")
    doc.close(True)
finally: stop(pr,desk)
out["DIFFS"]=diffs
json.dump(out,open('/downloads/dabi/x18/run/lo18c.json','w'),ensure_ascii=False,indent=1); print(json.dumps(out,ensure_ascii=False))
