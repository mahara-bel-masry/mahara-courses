import sys, json; sys.path.insert(0, '/downloads/dabi/x17/assets')
from common15 import *
import common15, uno
pr, desk = start()
doc = desk.loadComponentFromURL("private:factory/scalc", "_blank", 0, (pv("Hidden", True),))
sh = doc.Sheets.getByIndex(0)
rows = json.load(open('/downloads/dabi/x17/run/p15rows.json'))
sh.getCellByPosition(0,0).String = "amount"
for i, r in enumerate(rows): sh.getCellByPosition(0, i+1).Value = r[4]
# quartile check on MS example
ex = [6,7,15,36,39,40,41,42,43,47,49]
for i, v in enumerate(ex): sh.getCellByPosition(3, i).Value = v
sh.getCellByPosition(5,0).Formula = "=QUARTILE.EXC(D1:D11;1)"
sh.getCellByPosition(5,1).Formula = "=QUARTILE.EXC(D1:D11;3)"
sh.getCellByPosition(5,2).Formula = "=QUARTILE.INC(D1:D11;1)"
sh.getCellByPosition(5,3).Formula = "=QUARTILE.INC(D1:D11;3)"
print("quart", [sh.getCellByPosition(5,i).Value for i in range(4)])
rng = CellRangeAddress(); rng.Sheet = 0; rng.StartColumn = 0; rng.StartRow = 0; rng.EndColumn = 0; rng.EndRow = 30
rect = uno.createUnoStruct("com.sun.star.awt.Rectangle"); rect.X = 500; rect.Y = 500; rect.Width = 11000; rect.Height = 7000
sh.Charts.addNewByName("H", rect, (rng,), True, True)
ch = sh.Charts.getByName("H").EmbeddedObject
m = ch.getChartTypeManager()
names = m.getAvailableServiceNames()
print([n for n in names if 'Hist' in n or 'Box' in n])
out={}
for n,key in (("com.sun.star.chart2.template.Histogram","H"),("com.sun.star.chart2.template.BoxWhisker","B")):
    try:
        if key=="B":
            sh.Charts.addNewByName("B", rect, (rng,), True, True); ch = sh.Charts.getByName("B").EmbeddedObject; m = ch.getChartTypeManager()
        tpl = m.createInstance(n); tpl.changeDiagram(ch.getFirstDiagram())
        cs = ch.getFirstDiagram().getCoordinateSystems()[0]
        out[key] = [x.getImplementationName() for x in cs.getChartTypes()]
        idx = 0 if key=="H" else 1
        shape = sh.getDrawPage().getByIndex(idx)
        flt = common15.CTX.ServiceManager.createInstanceWithContext("com.sun.star.drawing.GraphicExportFilter", common15.CTX); flt.setSourceDocument(shape)
        flt.filter((pv("URL", "file:///tmp/chart%s.png" % key), pv("MediaType", "image/png")))
    except Exception as e: out[key] = "err " + repr(e)[:200]
print(out)
doc.close(True); stop(pr, desk)
