import json
import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("the whole collection, then check it")
limit = 50
offset = 0
rows = []
pages = 0
while True:
    r = requests.get(BASE + "/items", params={"limit": limit, "offset": offset}, timeout=5)
    r.raise_for_status()
    body = r.json()
    rows.extend(body["data"])
    pages += 1
    if len(rows) >= body["meta"]["total"] or not body["data"]:
        break
    offset += limit
counts = requests.get(BASE + "/count", timeout=5).json()
print("pages", pages)
print("rows", len(rows))
print("unique ids", len({x["id"] for x in rows}))
print("requests spent on the items endpoint", counts["hits"]["/items"])
print("amount sum", round(sum(x["amount"] for x in rows), 2))
print("cities", sorted({x["city"] for x in rows}))
print("statuses", sorted({x["status"] for x in rows}))
with open("data/items.json", "w") as fh:
    json.dump(rows, fh, indent=0)
print("wrote data/items.json with rows", len(rows))
