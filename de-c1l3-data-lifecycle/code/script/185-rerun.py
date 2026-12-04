# Lesson 1.3: run the four stages again from the start and compare the final numbers with the first run.
import subprocess, sys, sqlite3
from common import versions
versions()
def snapshot():
    c = sqlite3.connect("run/lifecycle.db")
    return (c.execute("SELECT COUNT(*) FROM lines").fetchone()[0],
        c.execute("SELECT COUNT(*) FROM rejects").fetchone()[0],
            c.execute("SELECT ROUND(SUM(qty*unit_price),2) FROM lines").fetchone()[0])
first = snapshot(); print("first :", first)
for s in ("collect", "store", "process"): subprocess.run([sys.executable, "script/%s.py" % s], capture_output=True,
    check=True)
second = snapshot(); print("second:", second, "| same:", first == second)
# process alone twice, without store in between
subprocess.run([sys.executable, "script/process.py"], capture_output=True, check=True)
print("process run again on the same db:", snapshot(), "| same:", first == snapshot())
