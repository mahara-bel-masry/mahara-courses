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

for line in ["1001|Cairo|3|120.50", "1004|CAIRO|x|80.00", "1006||2|60.00", "1012|Aswan|0|50.00"]:
    print(line, "->", parse_row(line))
