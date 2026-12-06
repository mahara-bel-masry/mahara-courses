"""مصايد JSON: NaN مش رقم قانوني، والـensure_ascii بيغيّر الحجم."""
import json
from io_bench import DATA, load_rows, write_json

rows = load_rows()[:1000]
rows[0]["price"] = float("nan")
path = write_json(rows, DATA / "with_nan.json")
text = path.read_text(encoding="utf-8")
print("nan_written_as:", "NaN" in text)
print("json_loads_accepts_it:", json.loads(text)[0]["price"])

def reject_constant(name):
    raise ValueError(f"not valid JSON: {name}")

try:
    json.loads(text, parse_constant=reject_constant)
except ValueError as exc:
    print("strict_parser_error:", exc)

big = load_rows()
a = write_json(big, DATA / "orders_ascii.json", ensure_ascii=True)
b = write_json(big, DATA / "orders_utf8.json", ensure_ascii=False)
print("ensure_ascii_true_bytes:", a.stat().st_size)
print("ensure_ascii_false_bytes:", b.stat().st_size)
print("ascii_head:", a.read_text(encoding="utf-8")[:70])
print("utf8_head:", b.read_text(encoding="utf-8")[:70])
