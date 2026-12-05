kept = []
rejected = []
with open("data/rows.txt", encoding="utf-8") as f:
    for lineno, line in enumerate(f, 1):
        parts = [p.strip() for p in line.strip().split("|")]
        if len(parts) != 4:
            rejected.append((lineno, "field count", line.strip()))
            continue
        order_id, city, qty_text, price_text = parts
        if not city:
            rejected.append((lineno, "empty city", order_id))
            continue
        try:
            qty = int(qty_text)
            price = float(price_text)
        except ValueError:
            rejected.append((lineno, "not a number", order_id))
            continue
        if qty <= 0:
            rejected.append((lineno, "qty not positive", order_id))
            continue
        if price < 0:
            rejected.append((lineno, "negative price", order_id))
            continue
        kept.append((order_id, city.title(), qty, price))
print("rows read:", lineno)
print("kept:", len(kept))
print("rejected:", len(rejected))
print("revenue:", round(sum(q * p for _, _, q, p in kept), 2))
for r in rejected:
    print("  rejected", r)
