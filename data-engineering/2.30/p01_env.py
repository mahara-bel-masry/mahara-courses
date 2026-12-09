import os
from common import versions, rule, build_site, SITE, PAGES
versions()
rule("the local site we will work on")
build_site()
files = sorted(PAGES)
print("pages", len(files))
total = 0
for name in files:
    size = os.path.getsize(os.path.join(SITE, name))
    total += size
    print("file", name, size)
print("total bytes", total)
