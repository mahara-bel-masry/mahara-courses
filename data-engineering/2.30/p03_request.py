import http.client
from urllib.parse import urlparse
from common import versions, rule, serve
versions()
rule("one request, written out by hand")
httpd, base = serve()
u = urlparse(base)
con = http.client.HTTPConnection(u.hostname, u.port)
con.request("GET", "/index.html")
res = con.getresponse()
body = res.read()
print("status", res.status, res.reason)
print("headers", len(res.getheaders()))
print("content-type", res.getheader("Content-Type"))
print("content-length", res.getheader("Content-Length"))
print("body bytes", len(body))
print("first line", body.decode("utf-8").splitlines()[0])
con.close()
