# Lesson 1.8: the three stages of the made-up shop pipeline: load raw, clean, serve.
import csv, json, datetime
EXPECTED = ["order_id", "customer_id", "product_id", "qty", "order_date"]

def load_raw(con, folder):
    # read and check the orders header first: a stop must happen before we touch the old tables
    with open(f"{folder}/web_orders.csv", newline="") as f:
        r = csv.reader(f); head = next(r)
        if head != EXPECTED: raise SystemExit(f"load_raw stopped: expected columns {EXPECTED}, got {head}")
        orders = [[n] + row for n, row in enumerate(r, 2)]
    con.executescript("DROP TABLE IF EXISTS raw_orders; DROP TABLE IF EXISTS raw_payments; DROP TABLE IF EXISTS raw_products;"
                      "CREATE TABLE raw_orders(line_no, order_id, customer_id, product_id, qty, order_date);"
                      "CREATE TABLE raw_payments(line_no, order_id, amount);"
                      "CREATE TABLE raw_products(product_id, price);")
    con.executemany("INSERT INTO raw_orders VALUES (?,?,?,?,?,?)", orders)
    with open(f"{folder}/payments.jsonl") as f:
        con.executemany("INSERT INTO raw_payments VALUES (?,?,?)",
                        [(n, str(d["order_id"]), str(d["amount"])) for n, d in ((n, json.loads(l)) for n, l in enumerate(f, 1))])
    with open(f"{folder}/products.csv", newline="") as f:
        r = csv.reader(f); next(r)
        con.executemany("INSERT INTO raw_products VALUES (?,?)", list(r))
    con.commit()

def valid_date(s):
    try: datetime.date.fromisoformat(s); return True
    except ValueError: return False

def clean(con):
    con.executescript("DROP TABLE IF EXISTS clean_orders; DROP TABLE IF EXISTS rejects;"
                      "CREATE TABLE clean_orders(order_id INTEGER, customer_id, product_id, qty INTEGER, order_date);"
                      "CREATE TABLE rejects(line_no INTEGER, order_id, reason);")
    known = {p for (p,) in con.execute("SELECT product_id FROM raw_products")}
    seen = set()
    for line_no, oid, cust, prod, qty, day in con.execute("SELECT * FROM raw_orders ORDER BY line_no").fetchall():
        if oid in seen: reason = "duplicate"
        elif not qty.isdigit(): reason = "bad_qty"
        elif prod not in known: reason = "unknown_product"
        elif not valid_date(day): reason = "bad_date"
        else: reason = None
        seen.add(oid)
        if reason: con.execute("INSERT INTO rejects VALUES (?,?,?)", (line_no, oid, reason))
        else: con.execute("INSERT INTO clean_orders VALUES (?,?,?,?,?)", (int(oid), cust, prod, int(qty), day))
    con.commit()

def serve(con):
    con.executescript("DROP TABLE IF EXISTS daily_revenue; DROP TABLE IF EXISTS top_products; DROP TABLE IF EXISTS payment_check;"
        "CREATE TABLE daily_revenue AS SELECT o.order_date AS day, COUNT(*) AS orders, SUM(o.qty * p.price) AS revenue "
        "FROM clean_orders o JOIN raw_products p ON p.product_id = o.product_id GROUP BY o.order_date ORDER BY o.order_date;"
        "CREATE TABLE top_products AS SELECT o.product_id, SUM(o.qty) AS units, SUM(o.qty * p.price) AS revenue "
        "FROM clean_orders o JOIN raw_products p ON p.product_id = o.product_id GROUP BY o.product_id ORDER BY revenue DESC, o.product_id;"
        "CREATE TABLE payment_check AS SELECT o.order_id, o.qty * p.price AS expected, CAST(y.amount AS INTEGER) AS paid, "
        "CASE WHEN y.order_id IS NULL THEN 'no_payment' WHEN CAST(y.amount AS INTEGER) <> o.qty * p.price THEN 'amount_differs' "
        "ELSE 'ok' END AS status FROM clean_orders o JOIN raw_products p ON p.product_id = o.product_id "
        "LEFT JOIN raw_payments y ON y.order_id = CAST(o.order_id AS TEXT) ORDER BY o.order_id;")
    con.commit()
