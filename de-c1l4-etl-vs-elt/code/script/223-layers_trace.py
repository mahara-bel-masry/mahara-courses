# Lesson 1.4: follow one rejected row (order 1031, price "abc") through the four ELT tables.
import duckdb
from common import versions
versions()
con = duckdb.connect("run/elt.duckdb", read_only=True)
for t in ("raw", "typed", "checked", "verdict"):
    cols = [r[0] for r in con.execute(f"DESCRIBE {t}").fetchall()]
    row = con.execute(f"SELECT * FROM {t} WHERE src_line = 32").fetchone()
    print(t, "| columns:", len(cols), "| row:", row)
print("rows per table:", {t: con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
                          for t in ("raw", "typed", "checked", "verdict", "orders", "rejects")})
