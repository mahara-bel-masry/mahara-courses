import os
from html.parser import HTMLParser
from common import versions, rule, build_site, SITE

class Counter(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = {}
    def handle_starttag(self, tag, attrs):
        self.tags[tag] = self.tags.get(tag, 0) + 1

versions()
rule("the page is a tree of tags, not text")
build_site()
for name in ("index.html", "products.html"):
    c = Counter()
    c.feed(open(os.path.join(SITE, name), encoding="utf-8").read())
    print("page", name, "tags", sum(c.tags.values()), "kinds", len(c.tags))
    print("counts", " ".join("%s=%d" % (k, c.tags[k]) for k in sorted(c.tags)))
