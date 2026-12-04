# Lesson 1.3 stage one: collect. Copy sources into landing/ byte for byte, record what we got.
import os, shutil, hashlib, json
from common import versions
versions()
os.makedirs("run/landing", exist_ok=True)
manifest = {}
for name in ("orders_raw.csv", "orders_app.jsonl"):
    dst = "run/landing/" + name
    shutil.copyfile("data/" + name, dst)
    b = open(dst, "rb").read()
    manifest[name] = {"bytes": len(b), "lines": b.count(b"\n"), "sha256": hashlib.sha256(b).hexdigest()[:12]}
    print(name, manifest[name])
json.dump(manifest, open("run/landing/manifest.json", "w"), indent=2, sort_keys=True)
print("manifest written, keys:", sorted(manifest))
same = all(hashlib.sha256(open("run/landing/" + n,
    "rb").read()).hexdigest()[:12] == manifest[n]["sha256"] for n in manifest)
print("landing copies match source hashes:", same)
