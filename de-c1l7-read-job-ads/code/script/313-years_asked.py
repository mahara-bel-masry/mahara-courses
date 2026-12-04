# Lesson 1.7: the years of experience each ad asks for (smallest "N years" phrase in the research file).
import csv
from collections import Counter
from common import versions
versions()
ads = list(csv.DictReader(open("run/ads.csv", encoding="utf-8")))
with_years = [a for a in ads if a["years"]]
print("ads with a years number:", len(with_years), "| without:", len(ads) - len(with_years))
nums = [int(a["years"]) for a in with_years]
print("smallest:", min(nums), "| largest:", max(nums))
dist = Counter(int(a["years"]) for a in with_years)
print("ads per years value:", dict(sorted(dist.items())))
for lvl in ("Junior", "Mid", "Senior"):
    ys = [int(a["years"]) for a in ads if a["level"] == lvl and a["years"]]
    print(f"{lvl}: {len(ys)} ads with years, from {min(ys)} to {max(ys)}")
print("unstated ads with a years number:", sum(1 for a in ads if a["level"] == "unstated" and a["years"]))
