def summarize(kept):
    """Return (revenue, distinct order ids) for the kept rows."""
    distinct = set()
    total = 0
    for order_id, city, qty, price in kept:
        distinct.add(order_id)
        total += qty * price
    return round(total, 2), len(distinct)

kept = [
    ("1001", "Cairo", 3, 120.5),
    ("1002", "Giza", 1, 45.0),
    ("1003", "Alexandria", 2, 1200.0),
    ("1003", "Cairo", 2, 1200.0),
]
revenue, distinct = summarize(kept)
print("revenue:", revenue)
print("distinct:", distinct)
