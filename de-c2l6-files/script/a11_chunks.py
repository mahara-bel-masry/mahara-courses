"""ملف كبير: تقراه كله مرة واحدة، ولا على دفعات."""
import csv
import time
import tracemalloc
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
src = DATA / "orders.csv"


def full_load():
    with open(src, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    return len(rows), sum(int(r["qty"]) * float(r["price"]) for r in rows)


def chunked(size=5000):
    rows = 0
    total = 0.0
    chunks = 0
    with open(src, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        while True:
            block = []
            for rec in reader:
                block.append(rec)
                if len(block) == size:
                    break
            if not block:
                break
            chunks += 1
            rows += len(block)
            total += sum(int(r["qty"]) * float(r["price"]) for r in block)
    return rows, total, chunks


tracemalloc.start()
t = time.perf_counter()
n1, tot1 = full_load()
s1 = time.perf_counter() - t
p1 = tracemalloc.get_traced_memory()[1]
tracemalloc.stop()
print("full_rows:", n1, "full_total:", round(tot1, 2))
print("full_seconds:", round(s1, 3), "full_peak_kb:", round(p1 / 1024))

tracemalloc.start()
t = time.perf_counter()
n2, tot2, ch = chunked()
s2 = time.perf_counter() - t
p2 = tracemalloc.get_traced_memory()[1]
tracemalloc.stop()
print("chunk_rows:", n2, "chunk_total:", round(tot2, 2), "chunks:", ch)
print("chunk_seconds:", round(s2, 3), "chunk_peak_kb:", round(p2 / 1024))
print("same_total:", abs(tot1 - tot2) < 0.01)
print("peak_ratio:", round(p1 / p2, 1))
