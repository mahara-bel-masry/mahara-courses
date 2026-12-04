# Lesson 1.3: the manifest from the collect stage lets us notice if a landed file changed later.
import json, hashlib, shutil
from common import versions
versions()
m = json.load(open("run/landing/manifest.json"))
def verify():
    out = {}
    for n, info in m.items():
        out[n] = hashlib.sha256(open("run/landing/" + n, "rb").read()).hexdigest()[:12] == info["sha256"]
    return out
print("before:", verify())
shutil.copyfile("run/landing/orders_raw.csv", "run/orders_raw_backup.csv")
with open("run/landing/orders_raw.csv", "a") as f: f.write("1999,CZ,PEN,1,20.0,2026-11-29\n")
print("after one appended line:", verify())
shutil.copyfile("run/orders_raw_backup.csv", "run/landing/orders_raw.csv")
print("after restore:", verify())
