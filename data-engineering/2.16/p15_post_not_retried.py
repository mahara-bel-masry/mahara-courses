import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from common import versions, reset, rule, BASE

versions()
reset()
rule("POST is not retried by default")
print("default allowed methods", sorted(Retry.DEFAULT_ALLOWED_METHODS))
s = requests.Session()
s.mount("http://", HTTPAdapter(max_retries=Retry(total=3, status_forcelist=[503],
                                                 backoff_factor=0)))
r = s.post(BASE + "/submit", json={"id": "IT-0001"}, timeout=5)
counts = requests.get(BASE + "/count", timeout=5).json()
print("POST status", r.status_code, "attempts", counts["post_flaky"])
s.close()
