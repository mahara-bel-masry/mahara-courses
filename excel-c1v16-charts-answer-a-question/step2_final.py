import sys, json; sys.path.insert(0, '/downloads/dabi/x16/assets')
from common15 import *
import common15, uno
pr, desk = start()
doc = desk.loadComponentFromURL("private:factory/scalc", "_blank", 0, (pv("Hidden", True),))
sh = doc.Sheets.getByIndex(0)
for r, row in enumerate([("month", "amount"), ("Jan", 6810), ("Feb", 6315), ("Mar", 3975)]):
    for c, v in enumerate(row):
        cell = sh.getCellByPosition(c, r)
        if isinstance(v, str): cell.String = v
        else: cell.Value = v
rng = CellRangeAddress(); rng.Sheet = 0; rng.StartColumn = 0; rng.StartRow = 0; rng.EndColumn = 1; rng.EndRow = 3
rect = uno.createUnoStruct("com.sun.star.awt.Rectangle"); rect.X = 500; rect.Y = 500; rect.Width = 11000; rect.Height = 7000
sh.Charts.addNewByName("E", rect, (rng,), True, True)
ch = sh.Charts.getByName("E").EmbeddedObject
out = {}
ch.setPropertyValue("HasMainTitle", True) if False else None
dg = ch.getDiagram()
t = ch.getTitle() if hasattr(ch, "getTitle") else None
ch.HasMainTitle = True
ch.Title.String = "Sales fell from Jan to Mar"
out["title_after"] = ch.Title.String
ch.HasLegend = False
out["legend"] = ch.HasLegend
ax = ch.getFirstDiagram().getCoordinateSystems()[0].getAxisByDimension(1, 0)
sd = ax.getScaleData(); sd.Minimum = uno.Any("double", 0.0); ax.setScaleData(sd)
out["min"] = ax.getScaleData().Minimum
s = ch.getFirstDiagram().getCoordinateSystems()[0].getChartTypes()[0].getDataSeries()
out["series"] = len(s)
out["values"] = [list(x.getDataSequences()[0].getValues().getData()) if hasattr(x.getDataSequences()[0],"getValues") else None for x in s]
shape = sh.getDrawPage().getByIndex(0)
flt = common15.CTX.ServiceManager.createInstanceWithContext("com.sun.star.drawing.GraphicExportFilter", common15.CTX); flt.setSourceDocument(shape)
flt.filter((pv("URL", "file:///tmp/chartE.png"), pv("MediaType", "image/png")))
print(json.dumps(out))
doc.close(True); stop(pr, desk)
