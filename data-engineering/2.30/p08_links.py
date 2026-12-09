import os
from html.parser import HTMLParser
from urllib.parse import urljoin
from common import versions, rule, build_site, SITE, serve

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            for k, v in attrs:
                if k == "href":
                    self.hrefs.append(v)

versions()
rule("links: relative in the page, absolute after joining the base")
build_site()
httpd, base = serve()
p = Links()
p.feed(open(os.path.join(SITE, "index.html"), encoding="utf-8").read())
print("links", len(p.hrefs))
print("relative", len([h for h in p.hrefs if not h.startswith("http")]))
print("absolute", len([h for h in p.hrefs if h.startswith("http")]))
for h in p.hrefs:
    print("link", h, "->", urljoin(base + "/", h).replace(base, ""))
