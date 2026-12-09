import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("200 is not a promise of valid JSON")
r = requests.get(BASE + "/broken-json", timeout=5)
print("status", r.status_code)
print("body length", len(r.text))
print("body tail", repr(r.text[-12:]))
try:
    r.json()
    print("parsed")
except requests.exceptions.JSONDecodeError:
    print("JSONDecodeError raised")
print("text is still readable after the failure", r.text.startswith('{"data"'))
