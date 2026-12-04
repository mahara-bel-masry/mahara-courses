# Lesson 1.4 ELT: Load the raw file untouched (all text) into DuckDB, then Transform with SQL inside it.
import duckdb, os
from common import versions
versions()
if os.path.exists("run/elt.duckdb"): os.remove("run/elt.duckdb")
con = duckdb.connect("run/elt.duckdb")
con.execute("CREATE TABLE raw AS SELECT row_number() OVER () + 1 AS src_line, * "
            "FROM read_csv('data/orders_raw.csv', all_varchar=true)")
print("elt: loaded raw rows:", con.execute("SELECT COUNT(*) FROM raw").fetchone()[0])
con.execute("""CREATE TABLE typed AS SELECT src_line, TRY_CAST(order_id AS INTEGER) AS order_id,
    NULLIF(customer_id, '') AS customer_id, product_id, TRY_CAST(qty AS INTEGER) AS qty,
    TRY_CAST(unit_price AS DOUBLE) AS unit_price, TRY_CAST(order_date AS DATE) AS order_date FROM raw""")
con.execute("""CREATE TABLE checked AS SELECT *, CASE
    WHEN customer_id IS NULL THEN 'missing customer_id'
    WHEN qty IS NULL OR unit_price IS NULL OR order_date IS NULL THEN 'bad number or date'
    WHEN qty <= 0 THEN 'qty not positive' END AS other_reason FROM typed""")
con.execute("""CREATE TABLE verdict AS SELECT c.*, CASE
    WHEN EXISTS (SELECT 1 FROM checked e WHERE e.order_id = c.order_id AND e.src_line < c.src_line
                 AND e.other_reason IS NULL) THEN 'duplicate order_id'
    ELSE c.other_reason END AS reason FROM checked c""")
con.execute("CREATE TABLE orders AS SELECT src_line, order_id, customer_id, product_id, qty, unit_price, "
    "order_date "
            "FROM verdict WHERE reason IS NULL")
con.execute("CREATE TABLE rejects AS SELECT src_line, order_id, reason FROM verdict WHERE reason IS NOT NULL")
q = lambda s: con.execute(s).fetchone()[0]
print("elt: orders", q("SELECT COUNT(*) FROM orders"), "| rejected", q("SELECT COUNT(*) FROM rejects"))
