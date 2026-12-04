# Lesson 1.7: which keywords appear together in the same ad, and how many clouds an ad names.
import csv
from itertools import combinations
from collections import Counter
from common import versions
versions()
ads = list(csv.DictReader(open("run/ads.csv", encoding="utf-8")))
sets = [{k.split(" (")[0] for k in a["keywords"].split(";") if k} for a in ads]
names = ["SQL", "Python", "Data modeling", "Airflow", "Spark / PySpark", "dbt", "Kafka", "Databricks"]
pairs = Counter()
for s in sets:
    for p in combinations(sorted(s & set(names)), 2): pairs[p] += 1
for (x, y), c in pairs.most_common(6): print(f"{x} + {y}: {c}")
both = sum(1 for s in sets if {"SQL", "Python"} <= s)
print("SQL and Python together:", both, "| SQL without Python:", sum(1 for s in sets if "SQL" in s) - both,
      "| Python without SQL:", sum(1 for s in sets if "Python" in s) - both)
clouds = ("AWS", "Azure", "GCP / BigQuery")
n = Counter(len(s & set(clouds)) for s in sets)
print("ads naming 0, 1, 2, 3 of AWS, Azure, GCP:", [n[i] for i in range(4)])
