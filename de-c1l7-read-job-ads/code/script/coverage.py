# Lesson 1.7: how many ads are fully covered by the courses in the list, and which keywords are left over.
import csv
from collections import Counter
from common import versions
versions()
ads = list(csv.DictReader(open("run/ads.csv", encoding="utf-8")))
cmap = {r["keyword"]: r["course"] for r in csv.DictReader(open("data/course_map.csv", encoding="utf-8"))}
full = [a for a in ads if all(cmap[k] != "none" for k in a["keywords"].split(";") if k)]
print("ads where every keyword has a course:", len(full), "of", len(ads))
for lvl in ("Junior", "Mid", "Senior"):
    g = [a for a in ads if a["level"] == lvl]
    f = [a for a in g if a in full]
    print(f"  {lvl}: {len(f)} of {len(g)}")
left = Counter(k.split(" (")[0] for a in ads for k in a["keywords"].split(";") if k and cmap[k] == "none")
print("keywords with no course, ads naming each:")
for k, v in left.most_common(): print(f"  {k}: {v}")
named = sum(1 for a in ads for k in a["keywords"].split(";") if k)
miss = sum(left.values())
print("keyword mentions:", named, "| with a course:", named - miss, "| without:", miss)
demand = Counter()
for a in ads:
    for c in {cmap[k] for k in a["keywords"].split(";") if k and cmap[k] != "none"}:
        demand[int(c)] += 1
print("ads naming at least one keyword taught in course:")
for k, v in sorted(demand.items()): print(f"  course {k}: {v}")
