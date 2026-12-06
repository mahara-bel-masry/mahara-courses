"""أول لفة: نقرا الـCSV بالـcsv ونكتبه تاني، ونقيس الوقت والحجم."""
import csv
import time
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
src = DATA / "orders.csv"
dst = DATA / "orders_copy.csv"

t0 = time.perf_counter()
rows = 0
with open(src, encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    with open(dst, "w", encoding="utf-8", newline="") as g:
        writer = csv.writer(g)
        writer.writerow(header)
        for rec in reader:
            writer.writerow(rec)
            rows += 1
seconds = time.perf_counter() - t0

print("header:", header)
print("columns:", len(header))
print("rows:", rows)
print("first_row:", header and next(csv.reader(open(src, encoding="utf-8")))[:3])
print("src_bytes:", src.stat().st_size)
print("dst_bytes:", dst.stat().st_size)
print("identical_size:", src.stat().st_size == dst.stat().st_size)
print("seconds_copy:", round(seconds, 3))
