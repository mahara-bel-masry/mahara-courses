# Lesson 1.4: run each path twice. Both rebuild their database from the file, so the second run matches the first.
import subprocess, sys, duckdb
from common import versions
versions()
def snap(path):
    con = duckdb.connect(path, read_only=True)
    r = (con.execute("SELECT COUNT(*), ROUND(SUM(qty*unit_price), 2) FROM orders").fetchone(),
         con.execute("SELECT COUNT(*) FROM rejects").fetchone()[0])
    con.close()
    return r
for name in ("etl", "elt"):
    first = snap(f"run/{name}.duckdb")
    subprocess.run([sys.executable, f"script/{name}.py"], capture_output=True, check=True)
    second = snap(f"run/{name}.duckdb")
    print(name, "first:", first, "| second:", second, "| same:", first == second)
