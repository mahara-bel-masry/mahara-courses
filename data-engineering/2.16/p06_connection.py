import os
import requests
from common import versions, reset, rule

versions()
reset()
rule("nothing listening on the other side")
port = int(os.environ.get("LAB_CLOSED_PORT", "8199"))
try:
    requests.get("http://127.0.0.1:%d/items" % port, timeout=1)
    print("returned")
except requests.ConnectionError:
    print("ConnectionError on a closed port")
    print("it is a RequestException", issubclass(requests.ConnectionError, requests.RequestException))
    print("timeout is separate", issubclass(requests.Timeout, requests.ConnectionError))
