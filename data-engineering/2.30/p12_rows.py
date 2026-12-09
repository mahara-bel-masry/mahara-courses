import http.client
from html.parser import HTMLParser
from urllib.parse import urlparse
from common import versions, rule, serve


class Table(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows, self.row, self.cell = [], None, None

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
rule("the same table, but the page comes over the network")
httpd, base = serve()
u = urlparse(base)
con = http.client.HTTPConnection(u.hostname, u.port)
con.request("GET", "/products.html")
res = con.getresponse()
body = res.read()
con.close()
print("status", res.status, "bytes", len(body))
t = Table()
t.feed(body.decode("utf-8"))
print("rows", len(t.rows), "columns", len(t.rows[0]))
data = t.rows[1:]
print("data rows", len(data))
print("first", " | ".join(data[0]))
print("last", " | ".join(data[-1]))
