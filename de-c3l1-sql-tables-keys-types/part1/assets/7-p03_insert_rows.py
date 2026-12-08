from common import versions, rule, sqlite_con
from seed import CUSTOMERS, PROFILES, PRODUCTS, ORDERS, ITEMS

versions()
rule("fill the tables with rows")
con = sqlite_con()
con.executemany("INSERT INTO customers VALUES (?,?,?)", CUSTOMERS)
con.executemany("INSERT INTO customer_profile VALUES (?,?)", PROFILES)
con.executemany("INSERT INTO products VALUES (?,?,?)", PRODUCTS)
con.executemany("INSERT INTO orders VALUES (?,?,?,?)", ORDERS)
con.executemany("INSERT INTO order_items VALUES (?,?,?)", ITEMS)
con.commit()
for name, rows in (("customers", CUSTOMERS), ("customer_profile", PROFILES),
                   ("products", PRODUCTS), ("orders", ORDERS), ("order_items", ITEMS)):
    got = con.execute("SELECT count(*) FROM %s" % name).fetchone()[0]
    print("%-15s inserted %d rows in file %d" % (name, len(rows), got))
con.close()
