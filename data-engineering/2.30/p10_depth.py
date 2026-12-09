import os
from html.parser import HTMLParser
from common import versions, rule, build_site, SITE

VOID = {"meta", "br", "img", "input", "link", "hr"}

class Depth(HTMLParser):
    def __init__(self):
        super().__init__()
        self.d = 0
        self.max = 0
        self.path = []
        self.deepest = ""
    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        self.d += 1
        self.path.append(tag)
        if self.d > self.max:
            self.max = self.d
            self.deepest = ">".join(self.path)
    def handle_endtag(self, tag):
        if tag in VOID:
            return
        self.d -= 1
        if self.path:
            self.path.pop()

versions()
rule("how deep the tree goes")
build_site()
for name in ("index.html", "products.html", "docs/index.html"):
    p = Depth()
    p.feed(open(os.path.join(SITE, name), encoding="utf-8").read())
    print("page", name, "max depth", p.max, "path", p.deepest)
