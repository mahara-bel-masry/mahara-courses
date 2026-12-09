import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("one GET")
r = requests.get(BASE + "/items", params={"limit": 3}, timeout=5)
print("status", r.status_code)
print("content-type", r.headers.get("Content-Type"))
body = r.json()
print("top-level keys", sorted(body.keys()))
print("meta keys", sorted(body["meta"].keys()))
print("rows in this page", len(body["data"]))
print("total the API reports", body["meta"]["total"])
print("first id", body["data"][0]["id"])
print("first row", body["data"][0])
