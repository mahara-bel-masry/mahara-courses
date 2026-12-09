import http.client
from urllib.parse import urlparse
from common import versions, rule, serve
versions()
rule("three answers the server can give")
httpd, base = serve()
u = urlparse(base)
for path in ("/index.html", "/missing.html", "/docs"):
    con = http.client.HTTPConnection(u.hostname, u.port)
    con.request("GET", path)
    res = con.getresponse()
    res.read()
    print("path", path, "status", res.status, "location", res.getheader("Location"))
    con.close()
