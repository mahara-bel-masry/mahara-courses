# Lesson 1.8: one tested fix for each of the three breaks from break_it.py, on copies of the data.
import shutil, os, sqlite3
from common import versions
from pipe import load_raw, clean
versions()
shutil.rmtree("run/fix", ignore_errors=True); shutil.copytree("data", "run/fix")

# fix one: check the header before dropping the old tables (this is how pipe.load_raw is written)
con = sqlite3.connect(":memory:"); load_raw(con, "data")
p = "run/fix/web_orders.csv"
t = open(p).read().replace("qty", "quantity", 1); open(p, "w").write(t)
try: load_raw(con, "run/fix")
except SystemExit: pass
print("fix one, header checked first: raw_orders rows after the stop:",
      con.execute("SELECT COUNT(*) FROM raw_orders").fetchone()[0], "(the old load survived)")
con.execute("DROP TABLE raw_orders")
try: load_raw(con, "run/fix")
except SystemExit: pass
print("same break if the drop came first: raw_orders table still exists:",
      con.execute("SELECT COUNT(*) FROM sqlite_master WHERE name='raw_orders'").fetchone()[0] == 1)

# fix two: a sanity check between clean and serve: at least half the raw rows should survive
shutil.copy("data/web_orders.csv", p)
lines = open(p).read().splitlines()
out = [lines[0]]
for l in lines[1:]:
    c = l.split(","); y, m, d = c[4].split("-") if c[4].count("-") == 2 else (c[4], "", ""); c[4] = f"{d}/{m}/{y}" if m else c[4]; out.append(",".join(c))
open(p, "w").write("\n".join(out) + "\n")
def sanity(con):
    raw = con.execute("SELECT COUNT(*) FROM raw_orders").fetchone()[0]
    cl = con.execute("SELECT COUNT(*) FROM clean_orders").fetchone()[0]
    return raw, cl, cl * 2 >= raw
con = sqlite3.connect(":memory:"); load_raw(con, "run/fix"); clean(con)
raw, cl, ok = sanity(con)
print("fix two, sanity check on the broken copy: clean rows", cl, "of", raw, "raw | sane:", ok, "-> serve skipped")
load_raw(con, "data"); clean(con)
raw, cl, ok = sanity(con)
print("same check on the good data: clean rows", cl, "of", raw, "raw | sane:", ok, "-> serve would run")

# fix three: pre-flight check that all three files exist, before touching any table
os.remove("run/fix/payments.jsonl")
def load_guarded(con, folder):
    missing = [f for f in ["web_orders.csv", "payments.jsonl", "products.csv"] if not os.path.exists(f"{folder}/{f}")]
    if missing:
        print("fix three, pre-flight check: missing", missing, "-> stopped before touching the tables")
        return False
    load_raw(con, folder); return True
con = sqlite3.connect(":memory:"); load_raw(con, "data")
load_guarded(con, "run/fix")
print("raw_orders rows after the guarded stop:", con.execute("SELECT COUNT(*) FROM raw_orders").fetchone()[0])
shutil.rmtree("run/fix")
