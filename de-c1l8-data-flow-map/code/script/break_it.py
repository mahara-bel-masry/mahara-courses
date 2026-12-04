# Lesson 1.8: break the flow on purpose in a copy of the data and see where it stops.
import shutil, os, sqlite3
from common import versions
from pipe import load_raw, clean
versions()
shutil.rmtree("run/broken", ignore_errors=True); shutil.copytree("data", "run/broken")
# break one: rename a column in the header of the orders file
p = "run/broken/web_orders.csv"
t = open(p).read().replace("qty", "quantity", 1); open(p, "w").write(t)
con = sqlite3.connect(":memory:")
load_raw(con, "data")
print("before the break: raw_orders rows", con.execute("SELECT COUNT(*) FROM raw_orders").fetchone()[0])
try: load_raw(con, "run/broken")
except SystemExit as e: print("break one, renamed column: stopped | columns got:", str(e).split("got ")[1][:60])
print("after the stop: raw_orders rows", con.execute("SELECT COUNT(*) FROM raw_orders").fetchone()[0], "(the old load is still there)")
# break two: change every date to day/month/year in the copy
shutil.copy("data/web_orders.csv", p)
lines = open(p).read().splitlines()
out = [lines[0]]
for l in lines[1:]:
    c = l.split(","); y, m, d = c[4].split("-") if c[4].count("-") == 2 else (c[4], "", ""); c[4] = f"{d}/{m}/{y}" if m else c[4]; out.append(",".join(c))
open(p, "w").write("\n".join(out) + "\n")
con = sqlite3.connect(":memory:"); load_raw(con, "run/broken"); clean(con)
print("break two, dates d/m/y: clean rows", con.execute("SELECT COUNT(*) FROM clean_orders").fetchone()[0], "\n ",
      "| rejects by reason", con.execute("SELECT reason, COUNT(*) FROM rejects GROUP BY reason ORDER BY reason").fetchall())
print("no stop; raw = clean + rejected still holds:",
      con.execute("SELECT (SELECT COUNT(*) FROM raw_orders) = (SELECT COUNT(*) FROM clean_orders) + (SELECT COUNT(*) FROM rejects)").fetchone()[0] == 1)
# break three: delete the payments file
os.remove("run/broken/payments.jsonl")
try: load_raw(sqlite3.connect(":memory:"), "run/broken")
except FileNotFoundError as e: print("break three, missing file stops at:", type(e).__name__, os.path.basename(e.filename))
shutil.rmtree("run/broken")
