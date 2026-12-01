# Lesson 15 step 2b: more DataPilot layouts in LibreOffice 26.8.3.1 (nested rows, percent of row and column, running total and difference by month). Raw cells to json.
import sys, json; sys.path.insert(0, '/downloads/dabi/x15/assets')
from common15 import *
import uno
from com.sun.star.sheet.GeneralFunction import SUM
from com.sun.star.sheet import DataPilotFieldGroupInfo
from com.sun.star.sheet.DataPilotFieldGroupBy import MONTHS
from com.sun.star.sheet.DataPilotFieldReferenceType import ROW_PERCENTAGE, COLUMN_PERCENTAGE, RUNNING_TOTAL, ITEM_DIFFERENCE
from com.sun.star.sheet.DataPilotFieldReferenceItemType import PREVIOUS
out = {}; pr, desk = start()
def fresh(): return load(desk, "/tmp/p15.xlsx")
def setref(sh, name, typ, field=None, itype=None):
    d = sh.getDataPilotTables().getByName(name).getDataPilotFields().getByName("amount")
    ref = uno.createUnoStruct("com.sun.star.sheet.DataPilotFieldReference"); ref.ReferenceType = typ
    if field: ref.ReferenceField = field; ref.ReferenceItemType = itype
    d.Reference = ref
doc = fresh(); sh = doc.Sheets.getByIndex(0)
make_pivot(sh, "n1", 5, 30, 8, 0, rows=["region", "product"], data=[("amount", SUM)]); out["nested"] = grid(sh, 8, 0, 10, 14)
make_pivot(sh, "r1", 5, 30, 8, 18, rows=["region"], cols=["product"], data=[("amount", SUM)]); setref(sh, "r1", ROW_PERCENTAGE); out["row_pct"] = grid(sh, 8, 18, 14, 27)
make_pivot(sh, "c1", 5, 30, 8, 30, rows=["region"], cols=["product"], data=[("amount", SUM)]); setref(sh, "c1", COLUMN_PERCENTAGE); out["col_pct"] = grid(sh, 8, 30, 14, 39)
make_pivot(sh, "m1", 5, 30, 18, 0, rows=["date"], data=[("amount", SUM)])
info = DataPilotFieldGroupInfo(); info.HasDateValues = True; info.GroupBy = MONTHS; info.HasAutoStart = True; info.HasAutoEnd = True
sh.getDataPilotTables().getByName("m1").getDataPilotFields().getByName("date").createDateGroup(info)
setref(sh, "m1", RUNNING_TOTAL, "date", PREVIOUS)
out["running"] = grid(sh, 18, 0, 19, 8)
make_pivot(sh, "m2", 5, 30, 22, 0, rows=["date"], data=[("amount", SUM)])
sh.getDataPilotTables().getByName("m2").getDataPilotFields().getByName("date").createDateGroup(info)
setref(sh, "m2", ITEM_DIFFERENCE, "date", PREVIOUS)
out["diff_prev"] = grid(sh, 22, 0, 23, 8)
doc.close(True); stop(pr, desk)
json.dump(out, open("/tmp/p15_uno2.json", "w"), ensure_ascii=False); print("done")
