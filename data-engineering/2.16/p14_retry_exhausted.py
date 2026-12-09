import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from common import versions, reset, rule, BASE

versions()
reset()
rule("retries run out")
s = requests.Session()
retry = Retry(total=2, status_forcelist=[503], backoff_factor=0,
              allowed_methods=["GET"], raise_on_status=False)
s.mount("http://", HTTPAdapter(max_retries=retry))
r = s.get(BASE + "/always503", timeout=5)
counts = requests.get(BASE + "/count", timeout=5).json()
print("with retries: final status", r.status_code, "attempts", counts["always"])
s.close()
reset()
plain = requests.get(BASE + "/always503", timeout=5)
counts = requests.get(BASE + "/count", timeout=5).json()
print("without retries: final status", plain.status_code, "attempts", counts["always"])
