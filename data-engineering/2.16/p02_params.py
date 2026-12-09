import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("params instead of gluing the query string")
hand = BASE + "/items?limit=3&offset=5"
prepared = requests.Request("GET", BASE + "/items",
                            params={"limit": 3, "offset": 5}).prepare().url
print("hand-built ", hand)
print("prepared   ", prepared)
print("same string", hand == prepared)
r = requests.get(BASE + "/items", params={"limit": 3, "offset": 5}, timeout=5)
print("status", r.status_code, "returned", r.json()["meta"]["returned"],
      "offset", r.json()["meta"]["offset"])
