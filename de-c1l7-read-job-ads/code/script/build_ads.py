# Lesson 1.7: read the per-ad table from the research file, write run/ads.csv, check the keyword table.
import csv, re, os
from collections import Counter
from common import versions
versions()
lines = open("docs/research-ads-section.md", encoding="utf-8").read().split("\n")
published = {}
for l in lines:
    pat = r"\| (.+?) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$"
    m = re.match(pat, l)
    if m and m.group(1) != "Keyword": published[m.group(1)] = int(m.group(2))
names = sorted(published, key=len, reverse=True)
ads = []
for l in lines:
    p = [x.strip() for x in l.strip().strip("|").split(" | ")]
    if len(p) == 7 and p[0].isdigit():
        s, found = p[5], []
        for n in names:
            if n in s: found.append(n); s = s.replace(n, "", 1)
        assert not re.sub(r"[,\s]+", "", s), p[0]
        ads.append([p[0], p[1], p[2], p[3], p[4], ";".join(found), p[6]])
os.makedirs("run", exist_ok=True)
with open("run/ads.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["n", "region", "level", "years", "date", "keywords", "url"]); w.writerows(ads)
print("ads read:", len(ads), "| keywords in the published table:", len(published))
print("levels:", dict(Counter(a[2] for a in ads)))
print("regions:", dict(Counter(a[1] for a in ads)))
dated = sum(1 for a in ads if a[4] != "none")
print("ads that show a date:", dated, "| show no date:", len(ads) - dated)
count = Counter(k for a in ads for k in a[5].split(";") if k)
same = [k for k in published if count[k] == published[k]]
print("keywords whose recount equals the published count:", len(same), "of", len(published))
