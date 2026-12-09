import time
import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("429 and the Retry-After header")
r = requests.get(BASE + "/ratelimit", timeout=5)
print("first call status", r.status_code)
print("Retry-After header", r.headers.get("Retry-After"))
wait = float(r.headers["Retry-After"])
print("waiting seconds", wait)
time.sleep(wait)
r2 = requests.get(BASE + "/ratelimit", timeout=5)
print("second call status", r2.status_code)
print("server counts this as attempt", r2.json()["attempt"])
print("no retry happened by itself", r.status_code == 429 and r2.json()["attempt"] == 2)
