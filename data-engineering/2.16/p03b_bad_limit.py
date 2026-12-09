import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("the API caps the page size")
r = requests.get(BASE + "/items", params={"limit": 200}, timeout=5)
print("status", r.status_code)
print("body", r.json())
r2 = requests.get(BASE + "/items", params={"limit": 100}, timeout=5)
print("largest allowed status", r2.status_code, "returned", r2.json()["meta"]["returned"])
