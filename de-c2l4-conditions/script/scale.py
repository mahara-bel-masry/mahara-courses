# The same cleaning logic on the real file and on a hundred thousand rows.
import time

def clean(lines):
    kept, rejected = 0, 0
    for line in lines:
        parts = [p.strip() for p in line.strip().split("|")]
        if len(parts) != 4:
            rejected += 1
            continue
        order_id, city, qty_text, price_text = parts
        if not city:
            rejected += 1
            continue
        try:
            qty = int(qty_text)
            price = float(price_text)
        except ValueError:
            rejected += 1
            continue
        if qty <= 0 or price < 0:
            rejected += 1
            continue
        kept += 1
    return kept, rejected

with open("data/rows.txt", encoding="utf-8") as f:
    real = f.read().splitlines()

cities = ["Cairo", "Giza", "Alexandria", "Luxor", "Aswan"]
big = []
for i in range(100000):
    qty = (i % 7) + 1
    price = round(10 + (i % 500) / 4, 2)
    if i % 997 == 0:
        big.append("%d||%d|%.2f" % (200000 + i, qty, price))
    else:
        big.append("%d|%s|%d|%.2f" % (200000 + i, cities[i % 5], qty, price))

for name, lines in (("real file", real), ("generated", big)):
    start = time.perf_counter()
    kept, rejected = clean(lines)
    seconds = time.perf_counter() - start
    print("%s: rows %d | kept %d | rejected %d | %.6f s" % (name, len(lines), kept, rejected, seconds))
