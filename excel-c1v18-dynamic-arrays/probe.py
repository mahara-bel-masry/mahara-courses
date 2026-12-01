import sys, json; sys.path.insert(0, '/downloads/dabi/x18/assets')
from common15 import *
pr, desk = start(2018)
try:
    doc = desk.loadComponentFromURL("private:factory/scalc", "_blank", 0, (pv("Hidden", True),))
    sh = doc.Sheets.getByIndex(0)
    def cell(c, r): return sh.getCellByPosition(c, r)
    data=[("Cairo","Ali",300),("Giza","Said",120),("Cairo","Nabil",450),("Aswan","Hassan",80),("Giza","Yara",600),("Cairo","Samir",150)]
    for i,(a,b,c) in enumerate(data):
        cell(0,i).String=a; cell(1,i).String=b; cell(2,i).Value=c
    res={}
    tests={"FILTER":'=FILTER(B1:B6;A1:A6="Cairo")',"FILTER_nm":'=FILTER(B1:B6;A1:A6="Zed";"none")',"SORT":'=SORT(C1:C6;1;-1)',"SORTBY":'=SORTBY(B1:B6;C1:C6;-1)',"UNIQUE":'=UNIQUE(A1:A6)',"UNIQUE_once":'=UNIQUE(A1:A6;FALSE();TRUE())',"SEQUENCE":'=SEQUENCE(3)',"RANDARRAY":'=RANDARRAY(3;1;1;10;TRUE())',"LET":'=LET(x;5;y;x*2;y+1)',"XLOOKUP":'=XLOOKUP("Giza";A1:A6;C1:C6)',"TAKE":'=TAKE(C1:C6;2)',"HSTACK":'=HSTACK(A1:A2;C1:C2)'}
    for k,f in tests.items():
        r=sh.getCellRangeByPosition(4,0,4,4)
        r.clearContents(7)
        try:
            r.setArrayFormula(f)
            res[k]=[cell(4,i).String for i in range(5)]+[cell(4,0).getError()]
        except Exception as e: res[k]="EXC "+repr(e)[:100]
        # single cell normal formula
        c=cell(6,0); c.Formula=f
        res[k+"|single"]=[c.String,c.getError(),c.Formula]
    # prefix form
    c=cell(6,1); c.Formula='=_xlfn._xlws.FILTER(B1:B6;A1:A6="Cairo")'; res["prefixed"]=[c.String,c.getError(),c.Formula]
    json.dump(res,open('/downloads/dabi/x18/run/probe.json','w'),ensure_ascii=False,indent=1)
    print(json.dumps(res,ensure_ascii=False,indent=1))
    doc.close(True)
finally: stop(pr,desk)
