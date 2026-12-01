import sys, json; sys.path.insert(0, '/downloads/dabi/x16/assets')
from common15 import *
import common15, uno
pr, desk = start()
doc = desk.loadComponentFromURL("private:factory/scalc", "_blank", 0, (pv("Hidden", True),))
sh = doc.Sheets.getByIndex(0)
for r, row in enumerate([("month", "amount", "avg_price"), ("Jan", 6810, 72.45), ("Feb", 6315, 62.52), ("Mar", 3975, 47.32)]):
    for c, v in enumerate(row):
        cell = sh.getCellByPosition(c, r)
        if isinstance(v, str): cell.String = v
        else: cell.Value = v
rng = CellRangeAddress(); rng.Sheet = 0; rng.StartColumn = 0; rng.StartRow = 0; rng.EndColumn = 2; rng.EndRow = 3
rect = uno.createUnoStruct("com.sun.star.awt.Rectangle"); rect.X = 500; rect.Y = 500; rect.Width = 11000; rect.Height = 7000
sh.Charts.addNewByName("D", rect, (rng,), True, True)
ch = sh.Charts.getByName("D").EmbeddedObject
cs = ch.getFirstDiagram().getCoordinateSystems()[0]
ct = cs.getChartTypes()[0]; s = list(ct.getDataSeries())
s[1].setPropertyValue("AttachedAxisIndex", 1)
m = ch.getChartTypeManager(); tpl = m.createInstance("com.sun.star.chart2.template.ColumnWithLine"); print("tpl", tpl is not None)
tpl.changeDiagram(ch.getFirstDiagram())
cs = ch.getFirstDiagram().getCoordinateSystems()[0]
s = [x for t_ in cs.getChartTypes() for x in t_.getDataSeries()]
s[1].setPropertyValue("AttachedAxisIndex", 1)
print("types", [t.getImplementationName() for t in cs.getChartTypes()], "attached", [x.getPropertyValue("AttachedAxisIndex") for x in s])
try:
    dd = ch.getDiagram(); dd.HasSecondaryYAxis = True; print("secondary Y", dd.HasSecondaryYAxis)
except Exception as e: print("legacy err", repr(e)[:200])
try:
    ax2 = cs.getAxisByDimension(1, 1); sd = ax2.getScaleData(); print("axis2 exists", sd.Orientation if hasattr(sd,"Orientation") else "")
except Exception as e: print("axis2 err", repr(e)[:200])
shape = sh.getDrawPage().getByIndex(0)
flt = common15.CTX.ServiceManager.createInstanceWithContext("com.sun.star.drawing.GraphicExportFilter", common15.CTX); flt.setSourceDocument(shape)
flt.filter((pv("URL", "file:///tmp/chartD2.png"), pv("MediaType", "image/png")))
doc.close(True); stop(pr, desk)
