"""سطر لكل صف: تقرا ملف كبير صف صف من غير ما تحمّله كله."""
import json
import tracemalloc
from io_bench import DATA, load_rows, write_json, write_ndjson

rows = load_rows()
nd = write_ndjson(rows, DATA / "orders.ndjson")
one = write_json(rows, DATA / "orders_array.json")
print("ndjson_bytes:", nd.stat().st_size)
print("array_bytes:", one.stat().st_size)
print("ndjson_first_line:", nd.read_text(encoding="utf-8").splitlines()[0][:70])

tracemalloc.start()
count = 0
with open(nd, encoding="utf-8") as f:
    for line in f:
        json.loads(line)
        count += 1
peak_stream = tracemalloc.get_traced_memory()[1]
tracemalloc.stop()
print("stream_rows:", count, "peak_kb:", round(peak_stream / 1024))

tracemalloc.start()
loaded = json.loads(one.read_text(encoding="utf-8"))
peak_all = tracemalloc.get_traced_memory()[1]
tracemalloc.stop()
print("load_all_rows:", len(loaded), "peak_kb:", round(peak_all / 1024))
print("peak_ratio:", round(peak_all / peak_stream, 1))
