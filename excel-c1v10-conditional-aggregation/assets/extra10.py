# Lesson 10 extra: share of each action, average of averages vs overall average (python on the 24 open amounts, checked against LibreOffice values in scenario10.out)
import sys; sys.path.insert(0, "/downloads/dabi/x10/assets")
from common import calc
r = calc("/downloads/dabi/x10/data/scenario10.xlsx").active
rows = [(r.cell(i, 8).value, r.cell(i, 4).value) for i in range(2, 26)]
tot = sum(o for _, o in rows)
print("total open", tot, "rows", len(rows), "overall average", round(tot / len(rows), 2))
avgs = []
for a in ["legal", "escalate", "call", "reminder", "none"]:
    s = [o for x, o in rows if x == a]; avgs.append(sum(s) / len(s))
    print(a, "sum", sum(s), "share %", round(100 * sum(s) / tot, 1), "avg", round(sum(s) / len(s), 2))
print("average of the five averages", round(sum(avgs) / 5, 2))
