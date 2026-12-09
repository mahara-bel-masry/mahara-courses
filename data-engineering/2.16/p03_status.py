import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("status codes and raise_for_status")
for path in ("/status/404", "/status/500"):
    r = requests.get(BASE + path, timeout=5)
    print(path, "status", r.status_code, "error field", r.json()["error"])
    try:
        r.raise_for_status()
    except requests.HTTPError as e:
        print("  raised", type(e).__name__)
        print("  message", str(e))
ok = requests.get(BASE + "/items", params={"limit": 2}, timeout=5)
print("ok status", ok.status_code, "raise_for_status returns", ok.raise_for_status())
