# Same cleaning rules as clean_rows.py, but prints every row's decision and
# writes the two output files: data/clean.txt (kept) and data/rejected.txt (rejected).
kept = []
rejected = []
with open("data/rows.txt", encoding="utf-8") as f:
    for lineno, line in enumerate(f, 1):
        parts = [p.strip() for p in line.strip().split("|")]
        if len(parts) != 4:
            print("line", lineno, "| rejected | field count")
            rejected.append((lineno, "field count", "-"))
            continue
        order_id, city, qty_text, price_text = parts
        if not city:
            print("line", lineno, "| rejected | empty city |", order_id)
            rejected.append((lineno, "empty city", order_id))
            continue
        try:
            qty = int(qty_text)
            price = float(price_text)
        except ValueError:
            print("line", lineno, "| rejected | not a number |", order_id)
            rejected.append((lineno, "not a number", order_id))
            continue
        if qty <= 0:
            print("line", lineno, "| rejected | qty not positive |", order_id)
            rejected.append((lineno, "qty not positive", order_id))
            continue
        if price < 0:
            print("line", lineno, "| rejected | negative price |", order_id)
            rejected.append((lineno, "negative price", order_id))
            continue
        kept.append((order_id, city.title(), qty, price))
        print("line", lineno, "| kept |", order_id, "|", city.title(), "|", qty, "|", "%.2f" % price)
print("---")
print("rows read:", lineno, "| kept:", len(kept), "| rejected:", len(rejected))
print("revenue:", round(sum(q * p for _, _, q, p in kept), 2))
with open("data/clean.txt", "w", encoding="utf-8") as f:
    for order_id, city, qty, price in kept:
        f.write("%s|%s|%d|%.2f\n" % (order_id, city, qty, price))
with open("data/rejected.txt", "w", encoding="utf-8") as f:
    for lineno, reason, order_id in rejected:
        f.write("%d|%s|%s\n" % (lineno, reason, order_id))
