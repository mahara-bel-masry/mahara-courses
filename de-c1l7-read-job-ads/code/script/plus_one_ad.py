# Lesson 1.7 experiment: add one invented ad (SQL and Python only) and rerun
# the build_ads.py checks on the enlarged table. With --unknown-keyword the
# invented ad also says Rust, which is not in the 28-keyword table, so the
# matching assert stops the script with the ad number, on purpose.
import re, sys
from collections import Counter
from common import versions
versions()
lines = open("docs/research-ads-section.md", encoding="utf-8").read().split("\n")
kw = "SQL, Python"
if "--unknown-keyword" in sys.argv:
    kw = "SQL, Python, Rust"
invented = "| 54 | Egypt | Junior | 1 | 2026-11 | %s | https://example.invalid/invented-ad |" % kw
print("invented ad added:", invented)
lines.append(invented)
published = {}
for l in lines:
    pat = r"\| (.+?) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$"
    m = re.match(pat, l)
    if m and m.group(1) != "Keyword": published[m.group(1)] = int(m.group(2))
names = sorted(published, key=len, reverse=True)
ads = []
try:
    for l in lines:
        p = [x.strip() for x in l.strip().strip("|").split(" | ")]
        if len(p) == 7 and p[0].isdigit():
            s, found = p[5], []
            for n in names:
                if n in s: found.append(n); s = s.replace(n, "", 1)
            assert not re.sub(r"[,\s]+", "", s), p[0]
            ads.append([p[0], p[1], p[2], p[3], p[4], ";".join(found), p[6]])
except AssertionError as e:
    print("AssertionError:", e)
    sys.exit(1)
print("ads read:", len(ads), "| keywords in the published table:", len(published))
print("levels:", dict(Counter(a[2] for a in ads)))
print("regions:", dict(Counter(a[1] for a in ads)))
dated = sum(1 for a in ads if a[4] != "none")
print("ads that show a date:", dated, "| show no date:", len(ads) - dated)
count = Counter(k for a in ads for k in a[5].split(";") if k)
same = [k for k in published if count[k] == published[k]]
print("keywords whose recount equals the published count:", len(same), "of", len(published))
