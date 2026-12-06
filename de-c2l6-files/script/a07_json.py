"""JSON: نفس الصفوف كـ list of dicts، والأنواع بتفضل زي ما هي."""
import json
from io_bench import DATA, load_rows, write_json, read_json

rows = load_rows()
print("rows:", len(rows))
print("first_row_types:", {k: type(v).__name__ for k, v in list(rows[0].items())[:3]})

path = write_json(rows, DATA / "orders.json")
print("json_bytes:", path.stat().st_size)
print("csv_bytes:", (DATA / "orders.csv").stat().st_size)
print("json_head:", path.read_text(encoding="utf-8")[:60])

back = read_json(path)
print("read_back_rows:", len(back))
print("read_back_types:", {k: type(v).__name__ for k, v in list(back[0].items())[:3]})
print("same_first_row:", back[0] == rows[0])
print("null_roundtrip:", json.loads('{"a": null}'))
