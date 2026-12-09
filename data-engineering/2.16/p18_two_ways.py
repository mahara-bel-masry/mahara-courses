import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("two paging styles, one result")


def by_offset():
    rows, offset = [], 0
    while True:
        b = requests.get(BASE + "/items",
                         params={"limit": 50, "offset": offset}, timeout=5).json()
        rows.extend(b["data"])
        if len(rows) >= b["meta"]["total"] or not b["data"]:
            return rows
        offset += 50


def by_cursor():
    rows, after = [], ""
    while True:
        b = requests.get(BASE + "/cursor",
                         params={"limit": 40, "after": after}, timeout=5).json()
        rows.extend(b["data"])
        after = b["next"]
        if not after:
            return rows


a = by_offset()
b = by_cursor()
print("offset rows", len(a), "cursor rows", len(b))
print("same ids in the same order", [x["id"] for x in a] == [x["id"] for x in b])
print("offset sum", round(sum(x["amount"] for x in a), 2))
print("cursor sum", round(sum(x["amount"] for x in b), 2))
print("same sum", round(sum(x["amount"] for x in a), 2) == round(sum(x["amount"] for x in b), 2))
