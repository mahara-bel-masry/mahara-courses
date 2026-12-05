def parse_row(line):
    """Return (order, None) for a clean row, or (None, reason) for a rejected one."""
    parts = [p.strip() for p in line.strip().split("|")]
    if len(parts) != 4:
        return None, "field count"
    order_id, city, qty_text, price_text = parts
    if not city:
        return None, "empty city"
    try:
        qty = int(qty_text)
        price = float(price_text)
    except ValueError:
        return None, "not a number"
    if qty <= 0:
        return None, "qty not positive"
    if price < 0:
        return None, "negative price"
    return (order_id, city.title(), qty, price), None

def clean_rows(lines):
    """Return (kept, rejected); each rejected row is (lineno, reason, order_id)."""
    kept = []
    rejected = []
    for lineno, line in enumerate(lines, 1):
        order, reason = parse_row(line)
        if order is None:
            order_id = line.strip().split("|")[0].strip()
            rejected.append((lineno, reason, order_id))
            continue
        kept.append(order)
    return kept, rejected

def summarize(kept):
    """Return (revenue, distinct order ids) for the kept rows."""
    distinct = set()
    total = 0
    for order_id, city, qty, price in kept:
        distinct.add(order_id)
        total += qty * price
    return round(total, 2), len(distinct)

if __name__ == "__main__":
    with open("data/rows.txt", encoding="utf-8") as f:
        lines = f.readlines()
    kept, rejected = clean_rows(lines)
    revenue, distinct = summarize(kept)
    print("rows read:", len(lines))
    print("kept:", len(kept))
    print("rejected:", len(rejected))
    print("revenue:", revenue)
    for row in rejected:
        print("  rejected", row)
