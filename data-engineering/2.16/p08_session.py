import requests
from common import versions, reset, rule, BASE

versions()
reset()
rule("Session keeps headers between calls")
s = requests.Session()
s.headers.update({"X-Lab-Token": "abc123", "User-Agent": "de216-lab/1.0"})
a = s.get(BASE + "/echo", timeout=5).json()
print("with session, token echoed", a["token"], "user agent", a["user_agent"])
b = requests.get(BASE + "/echo", timeout=5).json()
print("without session, token empty", b["token"] == "",
      "user agent starts", b["user_agent"].split("/")[0])
s.close()
