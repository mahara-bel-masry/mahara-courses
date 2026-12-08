from common import versions, rule, sqlite_con
from seed import TABLES

versions()
rule("what the schema says about keys")
con = sqlite_con()
for name in TABLES:
    cols = con.execute("PRAGMA table_info(%s)" % name).fetchall()
    pk = [c["name"] for c in cols if c["pk"]]
    fks = con.execute("PRAGMA foreign_key_list(%s)" % name).fetchall()
    print("%-15s primary key %-22s foreign keys %d" % (name, ",".join(pk) or "none", len(fks)))
    for f in fks:
        print("   %s -> %s.%s" % (f["from"], f["table"], f["to"]))
rows = con.execute("SELECT count(*) FROM order_items WHERE order_id = 1 AND product_id = 1").fetchone()[0]
print("the pair order 1 and product 1 appears %d time" % rows)
con.close()
