import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("a server that keeps sending the same page")
after = ""
seen_cursors = set()
rows = []
pages = 0
while True:
    r = requests.get(BASE + "/loop", params={"after": after}, timeout=5)
    r.raise_for_status()
    body = r.json()
    pages += 1
    rows.extend(body["data"])
    if body["next"] in seen_cursors:
        print("cursor repeated at page", pages, "-> stop")
        break
    seen_cursors.add(body["next"])
    after = body["next"]
    if pages >= 10:
        print("page guard reached")
        break
print("pages requested", pages)
print("rows collected", len(rows))
print("unique ids", len({x["id"] for x in rows}))
print("duplicates", len(rows) - len({x["id"] for x in rows}))
