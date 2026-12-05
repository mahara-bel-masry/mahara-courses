def split_row(line):
    parts = [p.strip() for p in line.strip().split("|")]
    if len(parts) != 4:
        return None, "field count"
    return tuple(parts), None

order, reason = split_row("1001|Cairo|3|120.50")
print("order:", order)
print("reason:", reason)
order, reason = split_row("1004|CAIRO|x|80.00")
print("order:", order)
print("reason:", reason)
order, reason = split_row("1003 | Alexandria")
print("order:", order)
print("reason:", reason)
