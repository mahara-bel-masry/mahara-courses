import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("offset paging: read every page until the total is reached")
limit = 50
offset = 0
rows = []
pages = 0
total = None
while True:
    r = requests.get(BASE + "/items", params={"limit": limit, "offset": offset}, timeout=5)
    r.raise_for_status()
    body = r.json()
    total = body["meta"]["total"]
    rows.extend(body["data"])
    pages += 1
    if len(rows) >= total or not body["data"]:
        break
    offset += limit
print("page size", limit)
print("pages requested", pages)
print("rows collected", len(rows))
print("total the API reports", total)
print("unique ids", len({x["id"] for x in rows}))
print("collected equals total", len(rows) == total)
