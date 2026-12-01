# Lesson 15 mistakes (python 3.10.12 checks LibreOffice DataPilot cells from p15_uno.json). Excel not run.
import json, collections
rows = json.load(open("/tmp/p15rows.json")); o = json.load(open("/tmp/p15_uno.json"))
def cells(g): return {r[0]: r[1:] for r in g if r and r[0] not in ("", "Filter") and not r[0].startswith("#")}
sumby = lambda f: sum(r[4] for r in rows if f(r))
print("1 no refresh: changed cell (region, old, new)", o["changed_cell"], "| West before refresh", cells(o["e1_after_change_no_refresh"])["West"][0], "| West after refresh", cells(o["e1_after_refresh"])["West"][0], "| grand total before", cells(o["e1_after_change_no_refresh"])["Total Result"][0], "after", cells(o["e1_after_refresh"])["Total Result"][0])
t, c, n = cells(o["t_sum"]), cells(o["t_cnt"]), cells(o["t_cn"])
print("2 number stored as text (East row, value", o["text_cell_orig"][1], ") | East sum", t["East"][0], "vs Python", sumby(lambda r: r[1] == "East"), "| East count", c["East"][0], "| East count of numbers", n["East"][0], "| grand sum", t["Total Result"][0], "vs Python", sumby(lambda r: True), "| count grand", c["Total Result"][0], "count numbers grand", n["Total Result"][0])
b = cells(o["b1"])
print("3 blank region cell (row date", o["blank_row"][0], "amount", o["blank_row"][2], ") | rows shown", sorted(b), "| (empty) sum", b["(empty)"][0], "| North sum now", b["North"][0], "vs 6300 before")
g = cells(o["group_text_date"])
lost = [r for r in rows if r[0] == o["text_date_orig"]]
print("4 one date stored as text (", o["text_date_orig"], ") | Jan sum", g["Jan"][0], "vs Python", sumby(lambda r: r[0][5:7] == "01"), "| grand total", g["Total Result"][0], "vs Python", sumby(lambda r: True), "| lost amount", sumby(lambda r: True) - float(g["Total Result"][0]), "| Python amount of that date", sum(r[4] for r in lost))
s = collections.defaultdict(lambda: [0, 0, []])
for r in rows: s[r[1]][0] += r[4]; s[r[1]][1] += r[3]; s[r[1]][2].append(r[4] / r[3])
for k in sorted(s): print("5 ratio amount/qty", k, "| ratio of sums", round(s[k][0] / s[k][1], 4), "| mean of row ratios", round(sum(s[k][2]) / len(s[k][2]), 4))
print("5 overall | ratio of sums", round(sum(r[4] for r in rows) / sum(r[3] for r in rows), 4), "| mean of row ratios", round(sum(r[4] / r[3] for r in rows) / len(rows), 4))
ra = [sum(r[4] for r in rows if r[1] == k) / sum(1 for r in rows if r[1] == k) for k in ("East", "North", "West")]
print("6 average of region averages", round(sum(ra) / 3, 4), "| pivot grand average", cells(o["f_avg"])["Total Result"][0])
print("7 East rows", sum(1 for r in rows if r[1] == "East"), "North rows", sum(1 for r in rows if r[1] == "North"), "West rows", sum(1 for r in rows if r[1] == "West"))
