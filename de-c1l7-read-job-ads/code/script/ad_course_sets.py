# Lesson 1.7: how many different courses one ad touches, and which course sets repeat across ads.
import csv
from collections import Counter
from common import versions
versions()
ads = list(csv.DictReader(open("run/ads.csv", encoding="utf-8")))
cmap = {r["keyword"]: r["course"] for r in csv.DictReader(open("data/course_map.csv", encoding="utf-8"))}
sets = {a["n"]: tuple(sorted({int(cmap[k]) for k in a["keywords"].split(";") if k and cmap[k] != "none"}))
        for a in ads}
sizes = Counter(len(s) for s in sets.values())
print("courses touched per ad: fewest", min(sizes), "| most", max(sizes))
print("ads per number of courses:", dict(sorted(sizes.items())))
for lvl in ("Junior", "Mid", "Senior"):
    ns = [len(sets[a["n"]]) for a in ads if a["level"] == lvl]
    print(f"{lvl}: from {min(ns)} to {max(ns)} courses")
common = Counter(sets.values()).most_common(2)
for s, c in common: print("set", list(s), "appears in", c, "ads")
print("distinct course sets:", len(set(sets.values())), "of", len(ads), "ads")
