"""الجدول اللي بيحسم: نفس المية ألف صف في خمس صور."""
import pandas as pd
from io_bench import (DATA, load_rows, measure, print_table, read_csv, read_json,
                      read_ndjson, write_csv, write_json, write_ndjson)

rows = load_rows()
df = pd.read_csv(DATA / "orders.csv", dtype={"store_code": str}, parse_dates=["created_at"])


def write_xlsx(rows_, path):
    df.to_excel(path, index=False, sheet_name="orders")
    return path


def read_xlsx(path):
    return pd.read_excel(path, sheet_name="orders")


def write_pq(rows_, path):
    df.to_parquet(path, index=False, compression="snappy")
    return path


def read_pq(path):
    return pd.read_parquet(path)


print("rows:", len(rows))
results = [
    measure("csv", write_csv, read_csv, DATA / "cmp.csv", rows),
    measure("json", write_json, read_json, DATA / "cmp.json", rows),
    measure("ndjson", write_ndjson, read_ndjson, DATA / "cmp.ndjson", rows),
    measure("xlsx", write_xlsx, read_xlsx, DATA / "cmp.xlsx", rows, repeats=1),
    measure("parquet", write_pq, read_pq, DATA / "cmp.parquet", rows),
]
print_table(results)
best = min(results, key=lambda r: r["bytes"])
print("smallest:", best["label"], best["bytes"], "bytes")
print("csv_over_parquet:", round((DATA / "cmp.csv").stat().st_size / (DATA / "cmp.parquet").stat().st_size, 1))
