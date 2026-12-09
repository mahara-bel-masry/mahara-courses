import os
from html.parser import HTMLParser
from common import versions, rule, build_site, SITE

class Table(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.row = None
        self.cell = None
    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.cell = ""
    def handle_data(self, data):
        if self.cell is not None:
            self.cell += data
    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.row.append(self.cell.strip())
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.rows.append(self.row)
            self.row = None

versions()
rule("the table comes out as rows of cells")
build_site()
t = Table()
t.feed(open(os.path.join(SITE, "products.html"), encoding="utf-8").read())
print("rows", len(t.rows))
print("columns", len(t.rows[0]))
for r in t.rows[1:]:
    print("row", " | ".join(r))
