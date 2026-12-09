import http.client, os, sqlite3
from html.parser import HTMLParser
from urllib.parse import urlparse
from common import versions, rule, serve, DATA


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
rule("the rows land in a table with a key, not in a list")
httpd, base = serve()
u = urlparse(base)
con = http.client.HTTPConnection(u.hostname, u.port)
con.request("GET", "/products.html")
body = con.getresponse().read()
con.close()
t = Table()
t.feed(body.decode("utf-8"))
data = t.rows[1:]
db = os.path.join(DATA, "web.db")
if os.path.exists(db):
    os.remove(db)
c = sqlite3.connect(db)
c.execute("CREATE TABLE products (name TEXT PRIMARY KEY, price INTEGER NOT NULL, stock INTEGER NOT NULL)")
c.executemany("INSERT INTO products VALUES (?,?,?)", [(r[0], int(r[1]), int(r[2])) for r in data])
c.commit()
print("inserted", len(data))
print("rows in table", c.execute("SELECT count(*) FROM products").fetchone()[0])
print("stock total", c.execute("SELECT sum(stock) FROM products").fetchone()[0])
c.close()
