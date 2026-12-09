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
rule("one run from the request to the rows in the table")
httpd, base = serve()
u = urlparse(base)


def get(path):
    con = http.client.HTTPConnection(u.hostname, u.port)
    con.request("GET", path)
    res = con.getresponse()
    body = res.read()
    con.close()
    return res.status, res.getheader("Content-Type"), body


status, ctype, robots = get("/robots.txt")
blocked = [l.split(":", 1)[1].strip() for l in robots.decode("utf-8").splitlines() if l.lower().startswith("disallow")]
status, ctype, body = get("/products.html")
t = Table()
t.feed(body.decode("utf-8"))
data = t.rows[1:]
db = os.path.join(DATA, "web_gate.db")
if os.path.exists(db):
    os.remove(db)
c = sqlite3.connect(db)
c.execute("CREATE TABLE products (name TEXT PRIMARY KEY, price INTEGER NOT NULL, stock INTEGER NOT NULL)")
c.executemany("INSERT OR IGNORE INTO products VALUES (?,?,?)", [(r[0], int(r[1]), int(r[2])) for r in data])
c.commit()
n = c.execute("SELECT count(*) FROM products").fetchone()[0]
top = c.execute("SELECT name, price FROM products ORDER BY price DESC LIMIT 1").fetchone()
print("status", status, "content-type", ctype, "bytes", len(body))
print("disallow rules", len(blocked), "contact blocked", any("/contact.html".startswith(b) for b in blocked))
print("rows parsed", len(data), "rows stored", n)
print("dearest", top[0], top[1])
print("gate", "PASS" if (status == 200 and len(data) == 7 and n == 7) else "FAIL")
c.close()
