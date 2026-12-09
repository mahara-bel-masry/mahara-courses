import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("cursor paging: follow next until it comes back empty")
limit = 40
after = ""
rows = []
sizes = []
while True:
    r = requests.get(BASE + "/cursor", params={"limit": limit, "after": after}, timeout=5)
    r.raise_for_status()
    body = r.json()
    rows.extend(body["data"])
    sizes.append(body["returned"])
    after = body["next"]
    if not after:
        break
print("page size", limit)
print("rows per page", sizes)
print("pages requested", len(sizes))
print("rows collected", len(rows))
print("unique ids", len({x["id"] for x in rows}))
print("last page returned", sizes[-1])
