import sys, json, collections; sys.path.insert(0, '/downloads/dabi/x18/assets')
from common15 import *
rows = json.load(open('/downloads/dabi/x17/run/p15rows.json'))
pr, desk = start(2022); out={}; diffs=[]
try:
    doc = desk.loadComponentFromURL("private:factory/scalc", "_blank", 0, (pv("Hidden", True),)); sh = doc.Sheets.getByIndex(0)
    def cell(c,r): return sh.getCellByPosition(c,r)
    for j,h in enumerate(["Date","Region","Product","Qty","Amount"]): cell(j,0).String=h
    for i,r in enumerate(rows):
        cell(0,i+1).String=r[0]; cell(1,i+1).String=r[1]; cell(2,i+1).String=r[2]; cell(3,i+1).Value=r[3]; cell(4,i+1).Value=r[4]
    def arr(f,nr,nc,col0,row0=1):
        rg=sh.getCellRangeByPosition(col0,row0,col0+nc-1,row0+nr-1); rg.setArrayFormula(f)
        return [[(cell(col0+j,row0+i).Value if cell(col0+j,row0+i).String.lstrip('-').replace('.','',1).isdigit() else cell(col0+j,row0+i).String) for j in range(nc)] for i in range(nr)]
    def one(name,f,exp):
        c=cell(40,1); c.Formula=f; v=c.Value if not c.getError() else "ERR%d"%c.getError()
        ok=(isinstance(v,float) and abs(v-exp)<1e-9); out[name]={"formula":f,"result":v,"python":exp,"match":ok}
        if not ok: diffs.append(name)
    cnt=collections.Counter(r[2] for r in rows)
    out["product_counts_python"]=dict(cnt)
    one("E1_ink_count",'=COUNTIFS(C2:C31;"Ink")',float(cnt["Ink"]))
    one("E2_paper_ge600_rows",'=ROWS(FILTER(A2:E31;(C2:C31="Paper")*(E2:E31>=600)))',float(len([r for r in rows if r[2]=="Paper" and r[4]>=600])))
    one("E3_between_300_900_rows",'=ROWS(FILTER(A2:E31;(E2:E31>=300)*(E2:E31<=900)))',float(len([r for r in rows if 300<=r[4]<=900])))
    one("E4_qty_over_10_rows",'=ROWS(FILTER(A2:E31;D2:D31>10))',float(len([r for r in rows if r[3]>10])))
    one("E5_ink_over_500_sum",'=LET(f;FILTER(E2:E31;(C2:C31="Ink")*(E2:E31>500));SUM(f))',float(sum(r[4] for r in rows if r[2]=="Ink" and r[4]>500)))
    one("E6_ink_over_500_rows",'=LET(f;FILTER(E2:E31;(C2:C31="Ink")*(E2:E31>500));ROWS(f))',float(len([r for r in rows if r[2]=="Ink" and r[4]>500])))
    rg=sh.getCellRangeByPosition(42,1,42,1); rg.setArrayFormula('=COUNTA(UNIQUE(B2:B31&" "&C2:C31))'); v7=cell(42,1).Value
    out["E7_unique_joined"]={"formula":'=COUNTA(UNIQUE(B2:B31&" "&C2:C31))',"result":v7,"python":9.0,"match":v7==9.0}
    if v7!=9.0: diffs.append("E7")
    c=cell(43,1); c.Formula='=COUNTA(UNIQUE(B2:B31&" "&C2:C31))'; out["E7b_same_formula_normal_cell"]={"result":c.Value}
    one("E8_countifs_east",'=COUNTIFS(B2:B31;"East")',float(len([r for r in rows if r[1]=="East"])))
    g=arr('=SORT(C2:C31)',30,1,12); col=[x[0] for x in g]
    out["E9_sort_text"]={"first":col[0],"last":col[-1],"python_first":sorted(r[2] for r in rows)[0],"python_last":sorted(r[2] for r in rows)[-1],"counts_in_order":[col.count("Ink"),col.count("Paper"),col.count("Pens")],"sorted_match":col==sorted(r[2] for r in rows)}
    if not out["E9_sort_text"]["sorted_match"]: diffs.append("E9")
    g=arr('=UNIQUE(C2:C31)',3,1,14); out["E10_unique_product"]={"result":[x[0] for x in g]}
    seen=[]; [seen.append(r[2]) for r in rows if r[2] not in seen]; out["E10_unique_product"]["python"]=seen; out["E10_unique_product"]["match"]=[x[0] for x in g]==seen
    if not out["E10_unique_product"]["match"]: diffs.append("E10")
    # shuffle
    g1=arr('=SORTBY(SEQUENCE(10);RANDARRAY(10))',10,1,16); v1=[x[0] for x in g1]
    out["E11_shuffle"]={"first":v1,"is_permutation_of_1_to_10":sorted(v1)==[float(i) for i in range(1,11)]}
    doc.calculateAll(); v2=[cell(16,1+i).Value for i in range(10)]
    out["E11_shuffle"]["after_recalc"]=v2; out["E11_shuffle"]["still_permutation"]=sorted(v2)==[float(i) for i in range(1,11)]; out["E11_shuffle"]["order_changed"]=v1!=v2
    # sample data column
    g=arr('=RANDARRAY(30;1;30;1500;TRUE())',30,1,18); v=[x[0] for x in g]
    out["E12_sample_amounts"]={"count":len(v),"min":min(v),"max":max(v),"all_whole":all(float(x).is_integer() for x in v),"in_range":all(30<=x<=1500 for x in v)}
    if not out["E12_sample_amounts"]["in_range"]: diffs.append("E12")
    # text number in amount
    idx=[i for i,r in enumerate(rows) if r[4]==600][0]
    cell(4,idx+1).String="600"
    c=cell(40,2); c.Formula='=SUM(E2:E31)'; s=c.Value
    c=cell(40,3); c.Formula='=COUNT(E2:E31)'; n=c.Value
    c=cell(40,4); c.Formula='=ROWS(FILTER(E2:E31;E2:E31>500))'; fr=c.Value
    c=cell(40,5); c.Formula='=SUM(FILTER(E2:E31;E2:E31>500))'; fs=c.Value
    out["E13_text_number"]={"sum":s,"count_numbers":n,"filter_rows_over_500":fr,"filter_sum_over_500":fs,"python_sum_without_that_row":float(sum(r[4] for r in rows)-600),"python_rows_over_500_all":len([r for r in rows if r[4]>500]),"python_sum_over_500_without_that_row":float(sum(r[4] for r in rows if r[4]>500)-600)}
    doc.close(True)
finally: stop(pr,desk)
out["DIFFS"]=diffs
json.dump(out,open('/downloads/dabi/x18/run/lo18e.json','w'),ensure_ascii=False,indent=1)
print(json.dumps({k:v for k,v in out.items()},ensure_ascii=False)[:3500])
