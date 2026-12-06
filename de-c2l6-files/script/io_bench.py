"""دوال الكتابة والقراءة لكل صورة من صور نفس البيانات، ومقياس واحد للوقت والحجم."""
import csv
import json
import time
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
FIELDS = ["order_id", "store_code", "city", "qty", "price", "created_at", "status"]


def load_rows(path=None):
    """نقرا الـCSV مرة واحدة، وبنحوّل الأنواع زي ما المفروض تكون."""
    path = path or DATA / "orders.csv"
    rows = []
    with open(path, encoding="utf-8", newline="") as f:
        for rec in csv.DictReader(f):
            rows.append({
                "order_id": int(rec["order_id"]),
                "store_code": rec["store_code"],
                "city": rec["city"],
                "qty": int(rec["qty"]),
                "price": float(rec["price"]),
                "created_at": rec["created_at"],
                "status": rec["status"],
            })
    return rows


def write_csv(rows, path):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    return path


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_json(rows, path, **kw):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rows, f, **kw)
    return path


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_ndjson(rows, path):
    with open(path, "w", encoding="utf-8") as f:
        for rec in rows:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return path


def read_ndjson(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            out.append(json.loads(line))
    return out


def measure(label, writer, reader, path, rows=None, repeats=3):
    """أفضل زمن من 3 محاولات، والحجم من الملف نفسه."""
    best_w = None
    best_r = None
    data = None
    for _ in range(repeats):
        t = time.perf_counter()
        if rows is not None:
            writer(rows, path)
        else:
            writer(path)
        w = time.perf_counter() - t
        t = time.perf_counter()
        data = reader(path)
        r = time.perf_counter() - t
        best_w = w if best_w is None else min(best_w, w)
        best_r = r if best_r is None else min(best_r, r)
    return {"label": label, "bytes": path.stat().st_size, "write_s": round(best_w, 3),
            "read_s": round(best_r, 3), "records": len(data) if hasattr(data, "__len__") else None}


def print_table(results):
    print(f"{'format':<10} {'bytes':>10} {'MB':>7} {'write_s':>8} {'read_s':>7} {'records':>8}")
    for r in results:
        print(f"{r['label']:<10} {r['bytes']:>10} {r['bytes']/1_000_000:>7.2f} {r['write_s']:>8} {r['read_s']:>7} {r['records']:>8}")
