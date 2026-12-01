import sys, json; sys.path.insert(0, '/downloads/dabi/x18/assets')
from common15 import *
pr, desk = start(2019); out={}
try:
    doc = desk.loadComponentFromURL("private:factory/scalc", "_blank", 0, (pv("Hidden", True),)); sh = doc.Sheets.getByIndex(0)
    names=["Ali","Said","Ali","Nabil","Said","Hassan"]
    for i,n in enumerate(names): sh.getCellByPosition(0,i).String=n
    rg=sh.getCellRangeByPosition(2,0,2,1); rg.setArrayFormula('=UNIQUE(A1:A6;FALSE();TRUE())')
    out["once_list"]=[sh.getCellByPosition(2,i).String for i in range(2)]
    out["distinct_list"]=None
    rg=sh.getCellRangeByPosition(4,0,4,3); rg.setArrayFormula('=UNIQUE(A1:A6)'); out["distinct_list"]=[sh.getCellByPosition(4,i).String for i in range(4)]
    c=sh.getCellByPosition(6,0); c.Formula='=UNIQUE(A1:A4;FALSE();TRUE())'; 
    # none appears exactly once: Ali, Said twice each
    for i,n in enumerate(["Ali","Said","Ali","Said"]): sh.getCellByPosition(8,i).String=n
    c=sh.getCellByPosition(10,0); c.Formula='=UNIQUE(I1:I4;FALSE();TRUE())'; out["none_once"]={"error":c.getError(),"string":c.String}
    # SORT by column
    for j,v in enumerate([30,10,20]): sh.getCellByPosition(12+j,0).Value=v
    rg=sh.getCellRangeByPosition(12,2,14,2); rg.setArrayFormula('=SORT(M1:O1;1;1;TRUE())'); out["sort_by_col"]=[sh.getCellByPosition(12+j,2).Value for j in range(3)]
    # spilled range operator and @ in LO
    c=sh.getCellByPosition(16,0); c.Formula='=SUM(E1#)'; out["spill_ref_hash"]={"error":c.getError(),"string":c.String,"formula":c.Formula}
    c=sh.getCellByPosition(16,1); c.Formula='=@A1:A6'; out["at_operator"]={"error":c.getError(),"string":c.String,"formula":c.Formula}
    doc.close(True)
finally: stop(pr,desk)
json.dump(out,open('/downloads/dabi/x18/run/lo18b.json','w'),ensure_ascii=False,indent=1); print(json.dumps(out,ensure_ascii=False))
