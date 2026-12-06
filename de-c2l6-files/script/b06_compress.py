"""الضغط: نفس البيانات، مقاسات مختلفة، والوقت هو التمن."""
import time
import pandas as pd
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
df = pd.read_csv(DATA / "orders.csv", dtype={"store_code": str})

for comp in ("none", "snappy", "gzip"):
    path = DATA / f"orders_{comp}.parquet"
    t = time.perf_counter()
    df.to_parquet(path, index=False, compression=comp)
    w = time.perf_counter() - t
    t = time.perf_counter()
    pd.read_parquet(path)
    r = time.perf_counter() - t
    print(f"parquet_{comp}: bytes={path.stat().st_size} write_s={round(w, 3)} read_s={round(r, 3)}")

t = time.perf_counter()
df.to_csv(DATA / "orders.csv.gz", index=False, compression="gzip")
w = time.perf_counter() - t
t = time.perf_counter()
pd.read_csv(DATA / "orders.csv.gz", dtype={"store_code": str})
r = time.perf_counter() - t
print("csv_gzip: bytes=", (DATA / "orders.csv.gz").stat().st_size, "write_s=", round(w, 3), "read_s=", round(r, 3))
print("csv_plain_bytes:", (DATA / "orders.csv").stat().st_size)
