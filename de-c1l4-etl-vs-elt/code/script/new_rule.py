# Lesson 1.4: a rule changes after the load: "a missing customer_id is allowed, call the customer UNKNOWN".
# ELT: raw text is still inside the database, so the file can be gone. We hide the file to prove it.
import duckdb, os, shutil
from common import versions
versions()
shutil.copyfile("run/elt.duckdb", "run/elt_newrule.duckdb")
os.rename("data/orders_raw.csv", "data/orders_raw.hidden")
try:
    elt = duckdb.connect("run/elt_newrule.duckdb")
    elt.execute("CREATE TABLE orders_newrule AS SELECT src_line, order_id, COALESCE(customer_id, 'UNKNOWN') AS "
        "customer_id, "
                "product_id, qty, unit_price, order_date FROM verdict "
                "WHERE reason IS NULL OR reason = 'missing customer_id'")
    print("elt, file hidden: orders before", elt.execute("SELECT COUNT(*) FROM orders").fetchone()[0],
          "| after the new rule", elt.execute("SELECT COUNT(*) FROM orders_newrule").fetchone()[0],
          "| rows with UNKNOWN:",
              elt.execute("SELECT COUNT(*) FROM orders_newrule WHERE customer_id = 'UNKNOWN'").fetchone()[0])
    elt.close()
    etl = duckdb.connect("run/etl.duckdb", read_only=True)
    print("etl, file hidden: rows of order 1007 in orders:",
        etl.execute("SELECT COUNT(*) FROM orders WHERE order_id = 1007").fetchone()[0],
          "| in rejects:", etl.execute("SELECT src_line, reason FROM rejects WHERE order_id = 1007").fetchall())
    print("etl, file hidden: columns we kept for it in rejects:",
        [r[0] for r in etl.execute("DESCRIBE rejects").fetchall()])
finally:
    os.rename("data/orders_raw.hidden", "data/orders_raw.csv")
print("file restored:", os.path.exists("data/orders_raw.csv"))
