# Lesson 1.5: are the sizes stable? Rebuild all the files with make_data.py and compare every size.
import os, runpy, io, contextlib
from common import versions
versions()
def snap(): return {n: os.path.getsize("run/files/" + n) for n in sorted(os.listdir("run/files"))}
before = snap()
with contextlib.redirect_stdout(io.StringIO()): runpy.run_path("script/make_data.py", run_name="__main__")
after = snap()
for n in before: print(f"{n:26} before {before[n]:9} after {after[n]:9} same {before[n] == after[n]}")
print("all sizes identical:", before == after)
