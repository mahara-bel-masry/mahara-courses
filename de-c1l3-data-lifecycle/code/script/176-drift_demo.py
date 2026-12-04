# Lesson 1.3: the app changes its json. Three invented lines, each read the way process.py reads an order.
import json
from common import versions
versions()
lines = [
    '{"order_id": 3001, "customer_id": "CA", '
    '"items": [{"product_id": "PEN", "qty": 1, "unit_price": 20.0}], "order_date": "2026-11-27"}',
    '{"order_id": 3002, "customer_id": "CB", '
    '"items": [{"product_id": "PEN", "qty": 1, "unit_price": 20.0}], "order_date": "2026-11-27", '
    '"coupon": "WELCOME"}',
    '{"order_id": 3003, "customer_id": "CC", '
    '"products": [{"product_id": "PEN", "qty": 1, "unit_price": 20.0}], "order_date": "2026-11-27"}',
]
for ln in lines:
    d = json.loads(ln)
    try:
        print(d["order_id"], "items found:", len(d["items"]), "| keys:", sorted(d))
    except KeyError as e:
        print(d["order_id"], "KeyError:", e, "| keys:", sorted(d))
