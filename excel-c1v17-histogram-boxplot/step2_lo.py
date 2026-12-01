import sys, json; sys.path.insert(0, '/downloads/dabi/x17/assets')
from common15 import *
import common15, uno
pr, desk = start()
doc = desk.loadComponentFromURL("private:factory/scalc", "_blank", 0, (pv("Hidden", True),))
sh = doc.Sheets.getByIndex(0)
rows = json.load(open('/downloads/dabi/x17/run/p15rows.json'))
amts = [r[4] for r in rows]
regs = sorted(set(r[1] for r in rows))
out = {}
def cell(c, r): return sh.getCellByPosition(c, r)
for i, v in enumerate(amts): cell(0, i).Value = v          # A1:A30
A = "A1:A30"
for j, f in enumerate(["MIN", "MAX", "AVERAGE", "MEDIAN", "STDEV", "COUNT"]):
    cell(2, j).Formula = "=%s(%s)" % (f, A)
out["stats"] = {f: cell(2, j).Value for j, f in enumerate(["MIN", "MAX", "AVERAGE", "MEDIAN", "STDEV", "COUNT"])}
for k, q in enumerate([1, 2, 3]):
    cell(4, k).Formula = "=QUARTILE.INC(%s;%d)" % (A, q); cell(5, k).Formula = "=QUARTILE.EXC(%s;%d)" % (A, q)
out["q_inc"] = [cell(4, k).Value for k in range(3)]; out["q_exc"] = [cell(5, k).Value for k in range(3)]
ex = [6, 7, 15, 36, 39, 40, 41, 42, 43, 47, 49]
for i, v in enumerate(ex): cell(7, i).Value = v
cell(9, 0).Formula = "=QUARTILE.EXC(H1:H11;1)"; cell(9, 1).Formula = "=QUARTILE.EXC(H1:H11;3)"
out["ms_example_exc"] = [cell(9, 0).Value, cell(9, 1).Value]
# FREQUENCY with bin upper edges
def freq(edges, col):
    for i, e in enumerate(edges): cell(col, i).Value = e
    rngS = sh.getCellRangeByPosition(col + 1, 0, col + 1, len(edges))
    rngS.setArrayFormula("=FREQUENCY(%s;%s%d:%s%d)" % (A, chr(65 + col), 1, chr(65 + col), len(edges)))
    return [int(cell(col + 1, i).Value) for i in range(len(edges) + 1)]
out["freq200"] = freq([200, 400, 600, 800, 1000], 11)
out["freq100"] = freq([100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], 14)
out["countifs200"] = [int(0)]
cell(18, 0).Formula = '=COUNTIFS(%s;">0";%s;"<=200")' % (A, A); out["countifs200"] = [cell(18, 0).Value]
# per region quartiles via a filtered column
for g, rg in enumerate(regs):
    vals = [r[4] for r in rows if r[1] == rg]
    for i, v in enumerate(vals): cell(20 + g, i).Value = v
    rr = "%s%d:%s%d" % ("A", 1, "A", 1)
    from_c = "A"; 
    rowref = "$%s$%d:$%s$%d" % (chr(65 + 0), 1, chr(65 + len(vals) - 1), 1)
    # place each region in its own row range starting col U(20) -> use absolute positions
out["regions"] = {}
for g, rg in enumerate(regs):
    vals = [r[4] for r in rows if r[1] == rg]
    r0 = 40 + g
    for i, v in enumerate(vals): cell(i, r0).Value = v
    last = chr(65 + len(vals) - 1) if len(vals) <= 26 else "Z"
    ref = "A%d:%s%d" % (r0 + 1, last, r0 + 1)
    fs = {}
    for name, f in [("min", "MIN(%s)"), ("q1", "QUARTILE.INC(%s;1)"), ("med", "MEDIAN(%s)"), ("q3", "QUARTILE.INC(%s;3)"), ("max", "MAX(%s)"), ("mean", "AVERAGE(%s)"), ("n", "COUNT(%s)")]:
        c = cell(30 + g, ["min", "q1", "med", "q3", "max", "mean", "n"].index(name)); c.Formula = "=" + (f % ref); fs[name] = round(c.Value, 4)
    out["regions"][rg] = fs
# column chart of freq200 counts as the histogram stand in
for i, lab in enumerate(["0-200", "201-400", "401-600", "601-800", "801-1000", ">1000"]): cell(24, i).String = lab; cell(25, i).Value = out["freq200"][i]
rng = CellRangeAddress(); rng.Sheet = 0; rng.StartColumn = 24; rng.StartRow = 0; rng.EndColumn = 25; rng.EndRow = 5
rect = uno.createUnoStruct("com.sun.star.awt.Rectangle"); rect.X = 500; rect.Y = 500; rect.Width = 11000; rect.Height = 7000
sh.Charts.addNewByName("F", rect, (rng,), False, True)
ch = sh.Charts.getByName("F").EmbeddedObject
s = ch.getFirstDiagram().getCoordinateSystems()[0].getChartTypes()[0].getDataSeries()
out["chart_series"] = len(s); out["chart_values"] = [list(x.getDataSequences()[0].getValues().getData()) for x in s]
out["chart_type"] = ch.getFirstDiagram().getCoordinateSystems()[0].getChartTypes()[0].getImplementationName()
shape = sh.getDrawPage().getByIndex(0)
flt = common15.CTX.ServiceManager.createInstanceWithContext("com.sun.star.drawing.GraphicExportFilter", common15.CTX); flt.setSourceDocument(shape)
flt.filter((pv("URL", "file:///tmp/chartF.png"), pv("MediaType", "image/png")))
json.dump(out, open('/downloads/dabi/x17/run/lo17.json', 'w'), ensure_ascii=False)
print(json.dumps(out, ensure_ascii=False))
doc.close(True); stop(pr, desk)
