# Lesson 1.7: the first four keywords for each level and each region, counted from run/ads.csv.
import csv
from collections import Counter
from common import versions
versions()
ads = list(csv.DictReader(open("run/ads.csv", encoding="utf-8")))
def top(group, n=4):
    c = Counter(k.split(" (")[0] for a in group for k in a["keywords"].split(";") if k)
    return ", ".join(f"{k} {v}" for k, v in c.most_common(n))
for field, values in (("level", ("Junior", "Mid", "Senior")), ("region", ("Egypt", "Gulf"))):
    for v in values:
        group = [a for a in ads if a[field] == v]
        print(f"{v:7} ({len(group)} ads): {top(group)}")
for name in ("Azure", "GCP / BigQuery", "Databricks"):
    e = sum(1 for a in ads if a["region"] == "Egypt" and name in a["keywords"])
    g = sum(1 for a in ads if a["region"] == "Gulf" and name in a["keywords"])
    print(f"{name}: Egypt {e} of 22 | Gulf {g} of 22")
