import http.client
from urllib.parse import urlparse
from common import versions, rule, serve
versions()
rule("the same url with three different methods")
httpd, base = serve()
u = urlparse(base)
for method in ("GET", "HEAD", "POST"):
    con = http.client.HTTPConnection(u.hostname, u.port)
    con.request(method, "/index.html")
    res = con.getresponse()
    body = res.read()
    print("method", method, "status", res.status, "body bytes", len(body))
    con.close()
