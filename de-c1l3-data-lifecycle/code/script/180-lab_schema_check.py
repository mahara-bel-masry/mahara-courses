# Lesson 1.3 lab: check the shape of every json line before process touches it. Keys are listed by hand.
import json
from common import versions
versions()
NEED = {"order_id", "customer_id", "items", "order_date"}
def shape_problem(line):
    try:
        d = json.loads(line)
    except json.JSONDecodeError:
        return "not valid json"
    if not isinstance(d, dict):
        return "not an object"
    missing = sorted(NEED - set(d))
    if missing:
        return "missing keys: " + ", ".join(missing)
    if not isinstance(d["items"], list):
        return "items is not a list"
    return None
real = open("data/orders_app.jsonl").read().splitlines()
bad = [(i, shape_problem(l)) for i, l in enumerate(real, start=1) if shape_problem(l)]
print("real file:", len(real), "lines,", len(bad), "with a shape problem:", bad)
drift = [
    '{"order_id": 3001, "customer_id": "CA", "items": [], "order_date": "2026-11-27"}',
    '{"order_id": 3003, "customer_id": "CC", "products": [], "order_date": "2026-11-27"}',
    '{"order_id": 3004, "customer_id": "CD", "items": "PEN", "order_date": "2026-11-27"}',
    '[1, 2, 3]',
]
for l in drift:
    print(" ", l[:40], "->", shape_problem(l))
