import http.client
from urllib.parse import urlparse
from common import versions, rule, serve
versions()
rule("robots.txt says which paths the crawler leaves alone")
httpd, base = serve()
u = urlparse(base)
con = http.client.HTTPConnection(u.hostname, u.port)
con.request("GET", "/robots.txt")
res = con.getresponse()
text = res.read().decode("utf-8")
con.close()
print("status", res.status, "lines", len(text.strip().splitlines()))
rules = []
for line in text.strip().splitlines():
    key, _, val = line.partition(":")
    if key.strip().lower() == "disallow":
        rules.append(val.strip())
print("disallow rules", len(rules), rules)
for path in ("/index.html", "/products.html", "/contact.html"):
    blocked = any(path.startswith(r) for r in rules if r)
    print("path", path, "allowed" if not blocked else "disallowed")
