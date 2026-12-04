# Lesson 1.7: the Junior ads from Egypt, listed with their keywords and courses.
import csv
from collections import Counter
from common import versions
versions()
ads = list(csv.DictReader(open("run/ads.csv", encoding="utf-8")))
cmap = {r["keyword"]: r["course"] for r in csv.DictReader(open("data/course_map.csv", encoding="utf-8"))}
pick = [a for a in ads if a["region"] == "Egypt" and a["level"] == "Junior"]
print("Egypt and Junior ads:", len(pick), "| ad numbers:", [int(a["n"]) for a in pick])
for a in pick:
    keys = [k for k in a["keywords"].split(";") if k]
    courses = sorted({int(cmap[k]) for k in keys if cmap[k] != "none"})
    print(f"ad {a['n']:>2}: years {a['years'] or '-':>1} | {len(keys)} keywords | courses {courses}")
c = Counter(k.split(" (")[0] for a in pick for k in a["keywords"].split(";") if k)
print("most named:", ", ".join(f"{k} {v}" for k, v in c.most_common(4)))
no = sorted({k.split(" (")[0] for a in pick for k in a["keywords"].split(";") if k and cmap[k] == "none"})
print("keywords with no course in these ads:", no if no else "none")
