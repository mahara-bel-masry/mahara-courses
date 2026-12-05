import sys
path = sys.argv[1]
good, bad = [], []
for n, raw in enumerate(open(path, encoding="utf-8"), start=1):
    parts = [p.strip() for p in raw.rstrip("\n").split(";")]
    order_id, name, city, qty, price = parts
    try:
        qty_i = int(qty)
        price_f = float(price.replace(",", ""))
    except ValueError as e:
        bad.append((n, f"{e}"))
        continue
    if not name:
        bad.append((n, "empty name"))
        continue
    name = " ".join(name.split()).title()
    good.append((int(order_id), name, city.title(), qty_i, price_f))
for g in good:
    print(f"{g[0]} {g[1]:<14} {g[2]:<11} {g[3]:>2} x {g[4]:>8,.2f} = {g[3]*g[4]:>9,.2f}")
print("good:", len(good), "| bad:", len(bad))
for n, why in bad:
    print(f"line {n}: {why}")
print(f"total: {sum(g[3]*g[4] for g in good):,.2f}")
