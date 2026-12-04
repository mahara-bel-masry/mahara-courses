# Lesson 1.7: how many of the 53 ads name each keyword, counted by the written name.
# Missed and wrong matches were not tested.
import csv
from collections import Counter
from common import versions
versions()
ads = list(csv.DictReader(open("run/ads.csv", encoding="utf-8")))
count = Counter(k for a in ads for k in a["keywords"].split(";") if k)
print("keyword | ads naming it (of", len(ads), ")")
for k, c in count.most_common(10):
    print(f"{k[:34]:34} | {c}")
few = {k.split(" (")[0]: c for k, c in count.items() if c <= 10}
print("keywords named by at most 10 ads:", len(few), "of", len(count))
for k, v in few.items(): print(f"  {k}: {v}")
per_ad = sorted(len([k for k in a["keywords"].split(";") if k]) for a in ads)
print("keywords per ad: fewest", per_ad[0], "| most", per_ad[-1], "| total", sum(per_ad))
