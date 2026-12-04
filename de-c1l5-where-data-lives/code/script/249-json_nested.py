# Lesson 1.5: a nested JSON order (invented). One order holds a list of items. How does a table hold it?
import json, duckdb, os
from common import versions
versions()
orders = [{"order_id": 1, "customer": {"id": "CI", "city": "Cairo"}, "items": [
              {"product": "BAG", "qty": 1, "price": 150.0}, {"product": "PEN", "qty": 3, "price": 20.0}]},
          {"order_id": 2, "customer": {"id": "CD", "city": "Giza"}, "items": [
              {"product": "LAMP", "qty": 2, "price": 180.0}]}]
os.makedirs("run", exist_ok=True)
with open("run/nested.jsonl", "w") as f:
    for o in orders: f.write(json.dumps(o) + "\n")
con = duckdb.connect()
J = "read_json('run/nested.jsonl')"
print("types:", [(r[0], r[1]) for r in con.execute(f"DESCRIBE SELECT * FROM {J}").fetchall()])
print("rows as read:", con.execute(f"SELECT order_id, customer.city, len(items) FROM {J}").fetchall())
print("flat, one row per item:", con.execute(
    f"SELECT order_id, i.product, i.qty, i.price FROM (SELECT order_id, unnest(items) AS i "
    f"FROM {J}) ORDER BY 1, 2").fetchall())
print("revenue:", con.execute(f"SELECT SUM(i.qty * i.price) FROM (SELECT unnest(items) AS i "
                              f"FROM {J})").fetchone()[0])
