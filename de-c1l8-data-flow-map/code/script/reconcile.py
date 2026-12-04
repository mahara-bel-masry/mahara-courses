# Lesson 1.8: put a real count on the edges of the map and check that nothing disappeared on the way.
import sqlite3
from common import versions
versions()
con = sqlite3.connect("run/shop.db")
q = lambda s: con.execute(s).fetchone()[0]
src = {"orders": sum(1 for _ in open("data/web_orders.csv")) - 1, "payments": sum(1 for _ in open("data/payments.jsonl")),
       "products": sum(1 for _ in open("data/products.csv")) - 1}
raw = {"orders": q("SELECT COUNT(*) FROM raw_orders"), "payments": q("SELECT COUNT(*) FROM raw_payments"),
       "products": q("SELECT COUNT(*) FROM raw_products")}
for k in src: print(f"source -> raw {k}: {src[k]} -> {raw[k]} | equal: {src[k] == raw[k]}")
ok, rej = q("SELECT COUNT(*) FROM clean_orders"), q("SELECT COUNT(*) FROM rejects")
print(f"raw_orders -> clean_orders + rejects: {raw['orders']} -> {ok} + {rej} | equal: {raw['orders'] == ok + rej}")
rev_orders, units = q("SELECT SUM(orders) FROM daily_revenue"), q("SELECT SUM(units) FROM top_products")
print(f"clean_orders -> daily_revenue orders: {ok} -> {rev_orders} | equal: {ok == rev_orders}")
print(f"clean_orders units -> top_products units: {q('SELECT SUM(qty) FROM clean_orders')} -> {units}")
pc = q("SELECT COUNT(*) FROM payment_check")
print(f"clean_orders -> payment_check rows: {ok} -> {pc} | equal: {ok == pc}")
paid = q("SELECT COUNT(*) FROM payment_check WHERE status <> 'no_payment'")
orphan = q("SELECT COUNT(*) FROM raw_payments WHERE order_id NOT IN (SELECT CAST(order_id AS TEXT) FROM clean_orders)")
print(f"raw_payments -> paid rows + payments of rejected orders: {raw['payments']} -> {paid} + {orphan}")
print("  equal:", raw["payments"] == paid + orphan)
print("revenue the owner reads:", q("SELECT SUM(revenue) FROM daily_revenue"))
print("revenue of rejected rows with a valid qty and product (not counted):",
      q("SELECT SUM(CAST(r.qty AS INTEGER) * p.price) FROM raw_orders r JOIN rejects j ON j.line_no = r.line_no "
        "JOIN raw_products p ON p.product_id = r.product_id WHERE j.reason IN ('bad_date', 'duplicate')"))
