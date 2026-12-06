"""مقياس واحد لكل الصور: نفس الـ100 ألف صف، والحجم والوقت من الملف نفسه."""
from io_bench import (DATA, load_rows, measure, print_table, read_csv, read_json,
                      read_ndjson, write_csv, write_json, write_ndjson)

rows = load_rows()
print("rows:", len(rows))
results = [
    measure("csv", write_csv, read_csv, DATA / "bench.csv", rows),
    measure("json", write_json, read_json, DATA / "bench.json", rows),
    measure("ndjson", write_ndjson, read_ndjson, DATA / "bench.ndjson", rows),
]
print_table(results)
for r in results:
    print(r["label"], "bytes_per_row:", round(r["bytes"] / len(rows), 1))
