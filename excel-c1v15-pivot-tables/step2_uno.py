# Lesson 15 step 2: LibreOffice 26.8.3.1 DataPilot (its name for PivotTable) driven through UNO with the python bundled in LibreOffice. Writes raw pivot cells to json.
import sys, json; sys.path.insert(0, '/downloads/dabi/x15/assets')
from common15 import *
import uno
from com.sun.star.sheet.GeneralFunction import SUM, COUNT, COUNTNUMS, AVERAGE, MAX, MIN
from com.sun.star.sheet.DataPilotFieldReferenceType import TOTAL_PERCENTAGE
from com.sun.star.sheet import DataPilotFieldGroupInfo
from com.sun.star.sheet.DataPilotFieldGroupBy import MONTHS, QUARTERS
out = {}; pr, desk = start()
def fresh():
    return load(desk, "/tmp/p15.xlsx")
doc = fresh(); sh = doc.Sheets.getByIndex(0)
make_pivot(sh, "e1", 5, 30, 8, 0, rows=["region"], data=[("amount", SUM)]); out["e1"] = grid(sh, 8, 0, 10, 8)
make_pivot(sh, "e2", 5, 30, 8, 12, rows=["region"], cols=["product"], data=[("amount", SUM)]); out["e2"] = grid(sh, 8, 12, 14, 22)
for nm, fn, c in (("count", COUNT, 12), ("avg", AVERAGE, 15), ("max", MAX, 18), ("min", MIN, 21)):
    make_pivot(sh, "f_" + nm, 5, 30, c, 0, rows=["region"], data=[("amount", fn)]); out["f_" + nm] = grid(sh, c, 0, c + 1, 8)
# filter on a field: hide the North and West items (the stand-in for a slicer click on East)
t = make_pivot(sh, "pg", 5, 30, 8, 26, rows=["region", "product"], data=[("amount", SUM)])
rf = sh.getDataPilotTables().getByName("pg").getDataPilotFields().getByName("region")
its = rf.getItems()
for nm in ("North", "West"): its.getByName(nm).IsHidden = True
out["filter_east"] = grid(sh, 8, 26, 10, 36)
# percent of grand total
t = make_pivot(sh, "pc", 5, 30, 14, 26, rows=["region"], data=[("amount", SUM)])
d = sh.getDataPilotTables().getByName("pc").getDataPilotFields().getByName("amount")
ref = uno.createUnoStruct("com.sun.star.sheet.DataPilotFieldReference"); ref.ReferenceType = TOTAL_PERCENTAGE; d.Reference = ref
out["pct"] = grid(sh, 14, 26, 16, 34)
# refresh test: change one source cell after the pivot exists
before = sh.getCellByPosition(4, 1).Value
sh.getCellByPosition(4, 1).Value = before + 1000
out["changed_cell"] = [sh.getCellByPosition(1, 1).String, before, before + 1000]
out["e1_after_change_no_refresh"] = grid(sh, 8, 0, 10, 8)
sh.getDataPilotTables().getByName("e1").refresh()
out["e1_after_refresh"] = grid(sh, 8, 0, 10, 8)
doc.close(True)
# text number test
doc = fresh(); sh = doc.Sheets.getByIndex(0)
cell = sh.getCellByPosition(4, 2); out["text_cell_orig"] = [sh.getCellByPosition(1, 2).String, cell.Value]
cell.String = str(int(cell.Value))
make_pivot(sh, "t_sum", 5, 30, 8, 0, rows=["region"], data=[("amount", SUM)]); out["t_sum"] = grid(sh, 8, 0, 10, 8)
make_pivot(sh, "t_cnt", 5, 30, 12, 0, rows=["region"], data=[("amount", COUNT)]); out["t_cnt"] = grid(sh, 12, 0, 13, 8)
make_pivot(sh, "t_cn", 5, 30, 16, 0, rows=["region"], data=[("amount", COUNTNUMS)]); out["t_cn"] = grid(sh, 16, 0, 17, 8)
doc.close(True)
# blank region cell
doc = fresh(); sh = doc.Sheets.getByIndex(0)
sh.getCellByPosition(1, 3).String = ""; out["blank_row"] = [sh.getCellByPosition(0, 3).String, sh.getCellByPosition(3, 3).Value, sh.getCellByPosition(4, 3).Value]
make_pivot(sh, "b1", 5, 30, 8, 0, rows=["region"], data=[("amount", SUM)]); out["b1"] = grid(sh, 8, 0, 10, 9)
doc.close(True)
# date grouping by months
doc = fresh(); sh = doc.Sheets.getByIndex(0)
make_pivot(sh, "g1", 5, 30, 8, 0, rows=["date"], data=[("amount", SUM)])
fld = sh.getDataPilotTables().getByName("g1").getDataPilotFields().getByName("date")
info = DataPilotFieldGroupInfo(); info.HasDateValues = True; info.GroupBy = MONTHS; info.HasAutoStart = True; info.HasAutoEnd = True
try:
    fld.createDateGroup(info); out["group_months"] = grid(sh, 8, 0, 10, 9)
except Exception as e: out["group_months"] = "ERROR " + repr(e)[:200]
doc.close(True)
# date grouping when one date is text
doc = fresh(); sh = doc.Sheets.getByIndex(0)
c = sh.getCellByPosition(0, 4); out["text_date_orig"] = c.String; c.String = c.String
out["text_date_type"] = c.Type.value
make_pivot(sh, "g2", 5, 30, 8, 0, rows=["date"], data=[("amount", SUM)])
fld = sh.getDataPilotTables().getByName("g2").getDataPilotFields().getByName("date")
try:
    fld.createDateGroup(info); out["group_text_date"] = grid(sh, 8, 0, 10, 9)
except Exception as e: out["group_text_date"] = "ERROR " + repr(e)[:200]
doc.close(True)
# lab pivot: product on rows, months of date on columns, sum of amount; second data field qty summed
doc = fresh(); sh = doc.Sheets.getByIndex(0)
make_pivot(sh, "lab", 5, 30, 8, 0, rows=["product"], cols=["date"], data=[("amount", SUM)])
fld = sh.getDataPilotTables().getByName("lab").getDataPilotFields().getByName("date")
fld.createDateGroup(info); out["lab_months"] = grid(sh, 8, 0, 13, 10)
make_pivot(sh, "lab2", 5, 30, 8, 14, rows=["product"], data=[("qty", SUM)]); out["lab_qty"] = grid(sh, 8, 14, 10, 20)
doc.close(True)
stop(pr, desk)
json.dump(out, open("/tmp/p15_uno.json", "w"), ensure_ascii=False)
print("done", len(out))
