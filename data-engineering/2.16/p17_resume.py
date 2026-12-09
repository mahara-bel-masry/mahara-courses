import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("a page fails in the middle: keep what you have, resume from there")
limit = 50
offset = 0
rows = []
try:
    while True:
        r = requests.get(BASE + "/items",
                         params={"limit": limit, "offset": offset, "fail_offset": 100},
                         timeout=5)
        r.raise_for_status()
        body = r.json()
        rows.extend(body["data"])
        if len(rows) >= body["meta"]["total"] or not body["data"]:
            break
        offset += limit
except requests.HTTPError as e:
    print("stopped on status", e.response.status_code, "reason", e.response.reason)
print("rows kept", len(rows))
print("next offset to ask for", offset)
while True:
    r = requests.get(BASE + "/items", params={"limit": limit, "offset": offset}, timeout=5)
    r.raise_for_status()
    body = r.json()
    rows.extend(body["data"])
    if len(rows) >= body["meta"]["total"] or not body["data"]:
        break
    offset += limit
print("after resume rows", len(rows))
print("unique ids", len({x["id"] for x in rows}))
