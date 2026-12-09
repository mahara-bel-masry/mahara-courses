import os
import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("which exception for which failure")
cases = []
try:
    requests.get(BASE + "/slow", params={"ms": 1200}, timeout=0.4)
except requests.Timeout as e:
    cases.append(("server too slow", type(e).__name__))
closed = int(os.environ.get("LAB_CLOSED_PORT", "8199"))
try:
    requests.get("http://127.0.0.1:%d/items" % closed, timeout=1)
except requests.ConnectionError as e:
    cases.append(("nothing listening", type(e).__name__))
try:
    requests.get(BASE + "/status/404", timeout=5).raise_for_status()
except requests.HTTPError as e:
    cases.append(("404", type(e).__name__))
try:
    requests.get(BASE + "/status/500", timeout=5).raise_for_status()
except requests.HTTPError as e:
    cases.append(("500", type(e).__name__))
try:
    requests.get(BASE + "/broken-json", timeout=5).json()
except requests.exceptions.JSONDecodeError as e:
    cases.append(("bad json", type(e).__name__))
for label, name in cases:
    print("%-18s %s" % (label, name))
print("cases covered", len(cases))
kinds = (requests.Timeout, requests.ConnectionError, requests.HTTPError,
         requests.exceptions.JSONDecodeError)
print("all are RequestException", all(issubclass(k, requests.RequestException) for k in kinds))
