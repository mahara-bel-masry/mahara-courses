# Lesson 16 step 2: LibreOffice 26.8.3.1 charts through UNO (python bundled with LibreOffice). Data are the lesson 15 sums. Excel not run.
import sys, json; sys.path.insert(0, '/downloads/dabi/x16/assets')
from common15 import *
import uno
rows = json.load(open("/tmp/p15rows.json"))
reg = {}; mon = {}; qty = {}
for d, r, p, q, a in rows:
    reg[r] = reg.get(r, 0) + a; m = d[5:7]; mon[m] = mon.get(m, 0) + a; qty[m] = qty.get(m, 0) + q
names = {"01": "Jan", "02": "Feb", "03": "Mar"}
pr, desk = start(); out = {}
doc = desk.loadComponentFromURL("private:factory/scalc", "_blank", 0, (pv("Hidden", True),))
sh = doc.Sheets.getByIndex(0)
def put(c0, r0, table):
    for r, row in enumerate(table):
        for c, v in enumerate(row):
            cell = sh.getCellByPosition(c0 + c, r0 + r)
            if isinstance(v, str): cell.String = v
            else: cell.Value = v
put(0, 0, [("region", "amount")] + [(k, reg[k]) for k in ("East", "North", "West")])
put(4, 0, [("month", "amount", "avg_price")] + [(names[m], mon[m], round(mon[m] / qty[m], 2)) for m in ("01", "02", "03")])
def mk(name, c0, r0, c1, r1, x, y, w=11000, h=7000):
    rng = CellRangeAddress(); rng.Sheet = 0; rng.StartColumn = c0; rng.StartRow = r0; rng.EndColumn = c1; rng.EndRow = r1
    rect = uno.createUnoStruct("com.sun.star.awt.Rectangle"); rect.X = x; rect.Y = y; rect.Width = w; rect.Height = h
    sh.Charts.addNewByName(name, rect, (rng,), True, True)
    return sh.Charts.getByName(name).EmbeddedObject
def series(ch):
    ct = ch.getFirstDiagram().getCoordinateSystems()[0].getChartTypes()[0]
    return ct, list(ct.getDataSeries())
def vals(s): return [list(ls.Values.getData()) for ls in s.getDataSequences()]
def png(name, path):
    shape = sh.getDrawPage().getByIndex("ABCD".index(name))
    flt = __import__("common15").CTX.ServiceManager.createInstanceWithContext("com.sun.star.drawing.GraphicExportFilter", __import__("common15").CTX); flt.setSourceDocument(shape)
    flt.filter((pv("URL", "file://" + path), pv("MediaType", "image/png")))
a = mk("A", 0, 0, 1, 3, 500, 5000)
ct, s = series(a); out["A_type"] = ct.getImplementationName(); out["A_series"] = len(s); out["A_values"] = vals(s[0])
try: png("A", "/tmp/chartA.png"); out["A_png"] = "ok"
except Exception as e: out["A_png"] = "ERR " + repr(e)[:150]
b = mk("B", 4, 0, 5, 3, 12000, 5000)
ct, s = series(b); out["B_values"] = vals(s[0])
try:
    b.setDiagram(b.createInstance("com.sun.star.chart.PieDiagram")); ct, s = series(b); out["B_pie_type"] = ct.getImplementationName(); out["B_pie_values"] = vals(s[0])
    png("B", "/tmp/chartB.png")
except Exception as e: out["B_pie"] = "ERR " + repr(e)[:200]
# truncated axis on the monthly column chart
c = mk("C", 4, 0, 5, 3, 500, 13000)
ax = c.getFirstDiagram().getCoordinateSystems()[0].getAxisByDimension(1, 0)
sd = ax.getScaleData(); out["C_default_min_auto"] = [sd.Minimum, sd.Maximum]
png("C", "/tmp/chartC0.png")
sd.Minimum = uno.Any("double", 3000.0); ax.setScaleData(sd); out["C_min_after"] = ax.getScaleData().Minimum
png("C", "/tmp/chartC1.png")
# dual axis: column amount plus avg_price on secondary axis
d = mk("D", 4, 0, 6, 3, 12000, 13000)
ct, s = series(d); out["D_attached_before"] = [x.getPropertyValue("AttachedAxisIndex") for x in s]; out["D_values"] = [vals(x) for x in s]
s[1].setPropertyValue("AttachedAxisIndex", 1); out["D_attached_after"] = [x.getPropertyValue("AttachedAxisIndex") for x in s]
png("D", "/tmp/chartD.png")
doc.storeToURL("file:///tmp/charts16.ods", ()); doc.close(True); stop(pr, desk)
json.dump(out, open("/tmp/p16_uno.json", "w"), ensure_ascii=False, default=str); print(json.dumps(out, ensure_ascii=False, default=str)[:1500])
