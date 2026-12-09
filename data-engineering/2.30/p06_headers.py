import http.client
from urllib.parse import urlparse
from common import versions, rule, serve
versions()
rule("the header that tells the client what the body is")
httpd, base = serve()
u = urlparse(base)
for path in ("/index.html", "/robots.txt", "/products.html"):
    con = http.client.HTTPConnection(u.hostname, u.port)
    con.request("GET", path)
    res = con.getresponse()
    res.read()
    print("path", path, "content-type", res.getheader("Content-Type"), "server", res.getheader("Server"))
    con.close()
