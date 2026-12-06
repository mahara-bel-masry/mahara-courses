"""يبني ملف الأوردرات اللي هنشتغل عليه في اللاب كله، ونسخة فيها صفوف بايظة."""
import csv
import random
from pathlib import Path

SEED = 26
N = 100_000
CITIES = ["Cairo", "Giza", "Alexandria", "القاهرة", "الإسكندرية",
          "El Sheikh Zayed, Giza", 'Sayeda "Zeinab"', "Mansoura"]
STATUS = ["new", "paid", "shipped", "cancelled"]
HEADER = ["order_id", "store_code", "city", "qty", "price", "created_at", "status"]


def row(i, rnd):
    return [
        100000 + i,
        f"{i % 40:03d}",
        CITIES[i % len(CITIES)],
        rnd.randint(1, 5),
        round(rnd.uniform(20, 400), 2),
        f"2026-11-{1 + (i % 28):02d} {i % 24:02d}:{(i * 7) % 60:02d}:00",
        STATUS[i % 4],
    ]


def main():
    rnd = random.Random(SEED)
    data = Path(__file__).resolve().parent.parent / "data"
    data.mkdir(exist_ok=True)
    clean = data / "orders.csv"
    with open(clean, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        for i in range(1, N + 1):
            w.writerow(row(i, rnd))

    dirty = data / "orders_dirty.csv"
    with open(clean, encoding="utf-8", newline="") as f, \
            open(dirty, "w", encoding="utf-8", newline="") as g:
        g.write(f.read())
    g = open(dirty, "a", encoding="utf-8", newline="")
    g.write('200001,007,Cairo,N/A,55.5,2026-11-03 10:00:00,new\n')
    g.write('200002,008,,120,80.0,2026-11-03 10:05:00,paid\n')
    g.write('200003,009,Giza,2,-15.0,2026-11-03 10:10:00,new\n')
    g.write('200004,010,Alexandria,3,42.0,not-a-date,new\n')
    g.write('200005,011,Mansoura,1,19.99,2026-11-03 10:20:00,\n')
    g.write('200006,012,Cairo,4,abc,2026-11-03 10:25:00,paid\n')
    g.close()

    print("rows:", N)
    print("columns:", len(HEADER), "->", ",".join(HEADER))
    print("clean_file:", clean.name, "size_bytes:", clean.stat().st_size)
    print("dirty_file:", dirty.name, "size_bytes:", dirty.stat().st_size)
    print("dirty_bad_rows:", 6)


main()
