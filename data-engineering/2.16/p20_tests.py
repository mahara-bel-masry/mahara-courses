import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from common import versions, reset, rule, BASE

versions()
reset()
rule("tests")
checks = []
checks.append(("200 on the items endpoint",
               requests.get(BASE + "/items", timeout=5).status_code == 200))
try:
    requests.get(BASE + "/status/404", timeout=5).raise_for_status()
    checks.append(("404 raises", False))
except requests.HTTPError:
    checks.append(("404 raises", True))
checks.append(("Timeout is a RequestException",
               issubclass(requests.Timeout, requests.RequestException)))
rows, offset, total = [], 0, None
while True:
    b = requests.get(BASE + "/items", params={"limit": 50, "offset": offset}, timeout=5).json()
    rows.extend(b["data"])
    total = b["meta"]["total"]
    if len(rows) >= total or not b["data"]:
        break
    offset += 50
checks.append(("offset paging collects the total", len(rows) == total))
s = requests.Session()
s.mount("http://", HTTPAdapter(max_retries=Retry(total=3, status_forcelist=[503],
                                                 backoff_factor=0, allowed_methods=["GET"])))
reset()
checks.append(("adapter retries a 503 and succeeds",
               s.get(BASE + "/flaky", timeout=5).status_code == 200))
s.close()
for name, ok in checks:
    print("%-38s %s" % (name, "ok" if ok else "FAILED"))
print("passed %d of %d" % (sum(1 for _, ok in checks if ok), len(checks)))
