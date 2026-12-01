import sys, json, os, zipfile, re; sys.path.insert(0, '/downloads/dabi/x18/assets')
from common15 import *
rows = json.load(open('/downloads/dabi/x17/run/p15rows.json'))
N = len(rows)  # 30, data rows 2..31
pr, desk = start(2018)
out = {}; diffs = []
try:
    doc = desk.loadComponentFromURL("private:factory/scalc", "_blank", 0, (pv("Hidden", True),))
    sh = doc.Sheets.getByIndex(0)
    def cell(c, r): return sh.getCellByPosition(c, r)
    for j, h in enumerate(["Date", "Region", "Product", "Qty", "Amount"]): cell(j, 0).String = h
    for i, r in enumerate(rows):
        cell(0, i + 1).String = r[0]; cell(1, i + 1).String = r[1]; cell(2, i + 1).String = r[2]
        cell(3, i + 1).Value = r[3]; cell(4, i + 1).Value = r[4]
    def val(c):
        if c.getError(): return "ERR%d:%s" % (c.getError(), c.String)
        return c.Value if c.Type.value == "VALUE" or (c.Type.value == "FORMULA" and c.String.replace('.', '', 1).replace('-', '', 1).isdigit()) else c.String
    def arr(name, formula, nr, nc, col0):
        rg = sh.getCellRangeByPosition(col0, 1, col0 + nc - 1, nr)
        rg.setArrayFormula(formula)
        res = []
        for i in range(nr):
            line = []
            for j in range(nc):
                c = cell(col0 + j, 1 + i); s = c.String
                line.append(("ERR%d" % c.getError()) if c.getError() else (c.Value if (s.lstrip('-').replace('.', '', 1).isdigit()) else s))
            res.append(line)
        out[name] = {"formula": formula, "cells": "%dx%d" % (nr, nc), "result": res}
        return res
    def cmp(name, got, exp):
        ok = got == exp
        if not ok: diffs.append(name)
        out[name]["python"] = exp; out[name]["match"] = ok
    col = 8
    # T1 FILTER one condition
    exp = [list(map(lambda x: x, r)) for r in rows if r[1] == "East"]
    exp = [[r[0], r[1], r[2], r[3], r[4]] for r in exp]
    g = arr("T1_filter_east", '=FILTER(A2:E31;B2:B31="East")', len(exp), 5, col); cmp("T1_filter_east", g, exp); col += 6
    # T2 AND
    exp = [[r[0], r[1], r[2], r[3], r[4]] for r in rows if r[1] == "North" and r[2] == "Ink"]
    g = arr("T2_and", '=FILTER(A2:E31;(B2:B31="North")*(C2:C31="Ink"))', len(exp), 5, col); cmp("T2_and", g, exp); col += 6
    # T3 OR
    exp = [[r[0], r[1], r[2], r[3], r[4]] for r in rows if r[1] == "East" or r[2] == "Ink"]
    g = arr("T3_or", '=FILTER(A2:E31;(B2:B31="East")+(C2:C31="Ink"))', len(exp), 5, col); cmp("T3_or", g, exp); col += 6
    # T4 if_empty
    g = arr("T4_if_empty", '=FILTER(A2:E31;B2:B31="Alex";"no rows")', 1, 1, col); cmp("T4_if_empty", g, [["no rows"]]); col += 6
    # T5 no if_empty
    c = cell(col, 1); c.Formula = '=FILTER(A2:E31;B2:B31="Alex")'
    out["T5_no_if_empty"] = {"formula": c.Formula, "error_code": c.getError(), "string": c.String}; col += 2
    # T6 SORT desc one column
    exp = [[v] for v in sorted([r[4] for r in rows], reverse=True)]
    g = arr("T6_sort_desc", '=SORT(E2:E31;1;-1)', N, 1, col); cmp("T6_sort_desc", g, exp); col += 2
    # T7 SORT table by amount desc (compare amounts column; ties order recorded)
    g = arr("T7_sort_table", '=SORT(A2:E31;5;-1)', N, 5, col)
    st = sorted(rows, key=lambda r: -r[4]); exp = [[r[0], r[1], r[2], r[3], r[4]] for r in st]
    out["T7_sort_table"]["python"] = exp; out["T7_sort_table"]["amounts_match"] = [x[4] for x in g] == [x[4] for x in exp]
    out["T7_sort_table"]["rows_as_sets_match"] = sorted(map(str, g)) == sorted(map(str, exp)); out["T7_sort_table"]["match_with_python_stable_tie_order"] = g == exp
    if not out["T7_sort_table"]["amounts_match"]: diffs.append("T7_sort_table")
    col += 6
    # T8 SORTBY region asc then amount desc
    st = sorted(rows, key=lambda r: (r[1], -r[4])); exp = [[r[0], r[1], r[2], r[3], r[4]] for r in st]
    g = arr("T8_sortby_two_keys", '=SORTBY(A2:E31;B2:B31;1;E2:E31;-1)', N, 5, col); cmp("T8_sortby_two_keys", g, exp); col += 6
    # T9 UNIQUE
    seen = []; [seen.append(r[1]) for r in rows if r[1] not in seen]
    g = arr("T9_unique_region", '=UNIQUE(B2:B31)', len(seen), 1, col); cmp("T9_unique_region", g, [[s] for s in seen]); col += 2
    # T10 UNIQUE two columns (rows)
    pairs = []; [pairs.append((r[1], r[2])) for r in rows if (r[1], r[2]) not in pairs]
    g = arr("T10_unique_region_product", '=UNIQUE(B2:C31)', len(pairs), 2, col); cmp("T10_unique_region_product", g, [list(p) for p in pairs]); col += 3
    # T11 exactly once on region+product pairs
    import collections
    cnt = collections.Counter((r[1], r[2]) for r in rows); once = [list(p) for p in pairs if cnt[p] == 1]
    out["pairs_count"] = {"distinct_pairs": len(pairs), "exactly_once_pairs": len(once)}
    if once:
        g = arr("T11_unique_exactly_once", '=UNIQUE(B2:C31;FALSE();TRUE())', len(once), 2, col); cmp("T11_unique_exactly_once", g, once)
    col += 3
    # T12 SORT(UNIQUE)
    g = arr("T12_sort_unique", '=SORT(UNIQUE(B2:B31))', len(seen), 1, col); cmp("T12_sort_unique", g, [[s] for s in sorted(seen)]); col += 2
    # T13 SORT(FILTER) amount > 500 desc by amount
    st = sorted([r for r in rows if r[4] > 500], key=lambda r: -r[4]); exp = [[r[0], r[1], r[2], r[3], r[4]] for r in st]
    g = arr("T13_sort_filter", '=SORT(FILTER(A2:E31;E2:E31>500);5;-1)', len(exp), 5, col)
    out["T13_sort_filter"]["python"] = exp; out["T13_sort_filter"]["amounts_match"] = [x[4] for x in g] == [x[4] for x in exp]
    if not out["T13_sort_filter"]["amounts_match"]: diffs.append("T13_sort_filter")
    col += 6
    # T14 LET
    def one(name, f, expv):
        c = cell(col, 1); c.Formula = f
        v = c.Value if not c.getError() else "ERR%d" % c.getError()
        out[name] = {"formula": f, "result": v, "string": c.String, "python": expv, "match": (abs(v - expv) < 1e-9) if isinstance(v, float) else False}
        if not out[name]["match"]: diffs.append(name)
    nsum = sum(r[4] for r in rows if r[1] == "North"); n_n = len([r for r in rows if r[1] == "North"])
    one("T14a_let_basic", '=LET(x;5;y;x*2;y+1)', 11.0)
    one("T14b_let_filter_sum", '=LET(rg;"North";f;FILTER(E2:E31;B2:B31=rg);SUM(f))', float(nsum))
    one("T14c_let_filter_avg", '=LET(rg;"North";f;FILTER(E2:E31;B2:B31=rg);AVERAGE(f))', nsum / n_n)
    one("T14d_sumif_same", '=SUMIF(B2:B31;"North";E2:E31)', float(nsum))
    one("T14e_rows_filter", '=ROWS(FILTER(A2:E31;B2:B31="East"))', float(len([r for r in rows if r[1] == "East"])))
    one("T14f_count_distinct", '=COUNTA(UNIQUE(B2:B31))', float(len(seen)))
    one("T14g_sum_unique_filter_top", '=SUM(LARGE(E2:E31;SEQUENCE(3)))', float(sum(sorted([r[4] for r in rows], reverse=True)[:3])))
    # LET name "c" problem
    c = cell(col, 1); c.Formula = '=LET(c;5;c+1)'; out["T14h_let_name_c"] = {"result": c.String, "error": c.getError()}
    # T15 SEQUENCE
    g = arr("T15a_sequence_5", '=SEQUENCE(5)', 5, 1, col + 2); cmp("T15a_sequence_5", g, [[1.0], [2.0], [3.0], [4.0], [5.0]])
    g = arr("T15b_sequence_3x2", '=SEQUENCE(3;2;10;5)', 3, 2, col + 4); cmp("T15b_sequence_3x2", g, [[10.0, 15.0], [20.0, 25.0], [30.0, 35.0]]); col += 8
    # T16 RANDARRAY
    g1 = arr("T16_randarray", '=RANDARRAY(5;3;1;100;TRUE())', 5, 3, col)
    flat = [x for r in g1 for x in r]
    out["T16_randarray"]["all_numbers"] = all(isinstance(x, float) for x in flat)
    out["T16_randarray"]["all_between_1_and_100"] = all(1 <= x <= 100 for x in flat if isinstance(x, float))
    out["T16_randarray"]["all_whole"] = all(float(x).is_integer() for x in flat if isinstance(x, float))
    doc.calculateAll()
    g2 = [[cell(col + j, 1 + i).Value for j in range(3)] for i in range(5)]
    out["T16_randarray"]["changes_after_recalc"] = g1 != g2
    out["T16_randarray"]["no_python_values_compared"] = "random values are not compared; only shape, range and whole numbers"
    for k in ["all_numbers", "all_between_1_and_100", "all_whole"]:
        if not out["T16_randarray"][k]: diffs.append("T16_" + k)
    col += 4
    g = arr("T16b_randarray_decimal", '=RANDARRAY(3;2;0;1;FALSE())', 3, 2, col)
    out["T16b_randarray_decimal"]["all_in_0_1"] = all(0 <= x <= 1 for r in g for x in r); col += 3
    c = cell(col, 1); c.Formula = '=RANDARRAY(1;1;10;5)'; out["T16c_randarray_min_gt_max"] = {"error": c.getError(), "string": c.String}; col += 1
    # T17 single-cell entry: no spill in LibreOffice
    c = cell(col, 1); c.Formula = '=FILTER(A2:E31;B2:B31="East")'
    nxt = cell(col, 2)
    out["T17_single_cell_no_spill"] = {"formula": c.Formula, "cell_string": c.String, "cell_below_string": nxt.String, "cell_right_string": cell(col + 1, 1).String}; col += 2
    # T18 SORTBY errors
    c = cell(col, 1); c.Formula = '=SORTBY(A2:A31;E2:E10)'; out["T18a_sortby_size_mismatch"] = {"error": c.getError(), "string": c.String}
    c = cell(col + 1, 1); c.Formula = '=SORTBY(A2:A31;E2:E31;2)'; out["T18b_sortby_order_2"] = {"error": c.getError(), "string": c.String}; col += 3
    # T19 xlsx save and look at the stored formula text
    p = "/downloads/dabi/x18/run/dyn18.xlsx"
    if os.path.exists(p): os.remove(p)
    doc.storeToURL("file://" + p, (pv("FilterName", "Calc MS Excel 2007 XML"),))
    z = zipfile.ZipFile(p); x = z.read("xl/worksheets/sheet1.xml").decode("utf8")
    fs = re.findall(r"<f[^>]*>([^<]*)</f>", x)
    keep = [f for f in fs if any(k in f for k in ("FILTER", "SORT", "UNIQUE", "LET", "RANDARRAY", "SEQUENCE"))]
    out["T19_xlsx_stored_formulas"] = {"count": len(keep), "samples": keep[:14]}
    doc.close(True)
    # reload the xlsx
    d2 = desk.loadComponentFromURL("file://" + p, "_blank", 0, (pv("Hidden", True),)); s2 = d2.Sheets.getByIndex(0)
    out["T19_reload_check"] = {"I2": s2.getCellByPosition(8, 1).String, "I2_formula": s2.getCellByPosition(8, 1).Formula}
    d2.close(True)
finally:
    stop(pr, desk)
out["DIFFS"] = diffs
json.dump(out, open("/downloads/dabi/x18/run/lo18.json", "w"), ensure_ascii=False, indent=1)
print("DIFFS", diffs)
for k, v in out.items():
    if k != "DIFFS": print(k, {a: b for a, b in v.items() if a not in ("result", "python")} if isinstance(v, dict) else v)
