# Lesson 1.7: read three ads the way a student would: each keyword on the ad, and the course that teaches it.
import csv
from common import versions
versions()
ads = {a["n"]: a for a in csv.DictReader(open("run/ads.csv", encoding="utf-8"))}
cmap = {r["keyword"]: r["course"] for r in csv.DictReader(open("data/course_map.csv", encoding="utf-8"))}
for n in ("10", "2", "4"):
    a = ads[n]
    keys = a["keywords"].split(";")
    print(f"ad {n}: {a['region']}, {a['level']}, years asked {a['years'] or 'none'}, {len(keys)} keywords")
    for k in keys:
        print(f"   {k.split(' (')[0]:34} -> course {cmap[k]}")
    gaps = [k.split(" (")[0] for k in keys if cmap[k] == "none"]
    print("   no course:", gaps if gaps else "none")
