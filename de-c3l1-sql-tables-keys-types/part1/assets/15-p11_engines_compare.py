from common import versions, rule, sqlite_con, duck_con
from seed import DDL, TABLES, CUSTOMERS, PROFILES, PRODUCTS, ORDERS, ITEMS

versions()
rule("the same tables in the two engines")
dcon = duck_con()
for stmt in DDL:
    dcon.execute(stmt)
dcon.executemany("INSERT INTO customers VALUES (?,?,?)", CUSTOMERS)
dcon.executemany("INSERT INTO customer_profile VALUES (?,?)", PROFILES)
dcon.executemany("INSERT INTO products VALUES (?,?,?)", PRODUCTS)
dcon.executemany("INSERT INTO orders VALUES (?,?,?,?)", ORDERS)
dcon.executemany("INSERT INTO order_items VALUES (?,?,?)", ITEMS)
for name in TABLES:
    n = dcon.execute("SELECT count(*) FROM %s" % name).fetchone()[0]
    print("duckdb %-15s rows %d" % (name, n))
print("duckdb types in the catalog")
for name in ("customers", "orders", "order_items"):
    rows = dcon.execute("SELECT column_name, data_type FROM information_schema.columns "
                        "WHERE table_name = ? ORDER BY ordinal_position", [name]).fetchall()
    print("   %-12s %s" % (name, ", ".join("%s %s" % (a, b) for a, b in rows)))
dcon.close()

con = sqlite_con()
print("sqlite declared types for the same tables")
for name in ("customers", "orders", "order_items"):
    rows = con.execute("PRAGMA table_info(%s)" % name).fetchall()
    print("   %-12s %s" % (name, ", ".join("%s %s" % (c["name"], c["type"]) for c in rows)))
print("sqlite row counts", ", ".join(
    "%s %d" % (n, con.execute("SELECT count(*) FROM %s" % n).fetchone()[0]) for n in TABLES))
con.close()
