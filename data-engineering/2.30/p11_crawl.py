import http.client, re
from urllib.parse import urlparse, urljoin
from common import versions, rule, serve
versions()
rule("the crawler starts from one page and follows the links")
httpd, base = serve()
u = urlparse(base)


def get(path):
    con = http.client.HTTPConnection(u.hostname, u.port)
    con.request("GET", path)
    res = con.getresponse()
    body = res.read()
    con.close()
    return res.status, body


seen, queue, total = set(), ["/index.html"], 0
while queue:
    path = queue.pop(0)
    if path in seen:
        continue
    seen.add(path)
    status, body = get(path)
    total += len(body)
    print("page", path, "status", status, "bytes", len(body))
    if path.endswith(".txt"):
        continue
    for href in re.findall(r'href="([^"]+)"', body.decode("utf-8")):
        nxt = urljoin(path, href)
        if nxt not in seen:
            queue.append(nxt)
print("pages", len(seen), "total bytes", total)
