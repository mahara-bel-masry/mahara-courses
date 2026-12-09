import inspect
import requests
from common import versions, reset, rule

versions()
reset()
rule("the default is no timeout at all")
sig = inspect.signature(requests.get)
print("requests.get parameters", list(sig.parameters))
sess = inspect.signature(requests.Session.request).parameters["timeout"]
print("Session.request parameter:", sess)
print("its default", sess.default)
print("default is None", sess.default is None)
