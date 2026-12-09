import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("timeout: the client gives up first")
try:
    requests.get(BASE + "/slow", params={"ms": 1500}, timeout=0.5)
    print("returned")
except requests.Timeout as e:
    print("timeout 0.5s against a 1500ms endpoint ->", type(e).__name__)
r = requests.get(BASE + "/slow", params={"ms": 1500}, timeout=3)
print("timeout 3s against the same endpoint -> status", r.status_code,
      "server says slept_ms", r.json()["slept_ms"])
