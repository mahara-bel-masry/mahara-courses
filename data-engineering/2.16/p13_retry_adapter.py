import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from common import versions, reset, rule, BASE

versions()
reset()
rule("let the adapter retry 503 for you")
s = requests.Session()
retry = Retry(total=3, status_forcelist=[503], backoff_factor=0, allowed_methods=["GET"])
s.mount("http://", HTTPAdapter(max_retries=retry))
r = s.get(BASE + "/flaky", timeout=5)
counts = requests.get(BASE + "/count", timeout=5).json()
print("final status", r.status_code)
print("attempts the server saw", counts["flaky"])
print("final body", r.json())
s.close()
