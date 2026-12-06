"""DictReader: الأعمدة بأسمائها بدل الأرقام."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
src = DATA / "orders.csv"

with open(src, encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    print("fieldnames:", reader.fieldnames)
    for i, rec in enumerate(reader):
        if i == 0:
            print("first_record:", {k: rec[k] for k in ("order_id", "store_code", "city")})
            print("city_by_name:", rec["city"], "| qty_by_name:", rec["qty"])
        if i == 2:
            break

out = DATA / "orders_small_dict.csv"
with open(out, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["city", "order_id", "qty"])
    writer.writeheader()
    writer.writerow({"order_id": 1, "city": "Cairo", "qty": 2})
    writer.writerow({"order_id": 2, "city": "Giza"})
print("written:", out.read_text(encoding="utf-8").splitlines())

try:
    with open(out, "a", encoding="utf-8", newline="") as f:
        csv.DictWriter(f, fieldnames=["city", "order_id", "qty"]).writerow(
            {"order_id": 3, "city": "Giza", "qty": 1, "oops": 1})
except ValueError as exc:
    print("unknown_field_error:", exc)

with open(out, "a", encoding="utf-8", newline="") as f:
    csv.DictWriter(f, fieldnames=["city", "order_id", "qty"],
                   extrasaction="ignore").writerow({"order_id": 3, "city": "Giza", "qty": 1, "oops": 1})
print("after_ignore:", out.read_text(encoding="utf-8").splitlines()[-1])
