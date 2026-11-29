# C2 L4 lab 1b: timing of the same indexes. NOT deterministic: milliseconds change from run to run and machine to machine.
import platform, time, faiss, numpy as np
faiss.omp_set_num_threads(1)
D, N, NQ, K = 384, 20000, 200, 10
rng = np.random.default_rng(7)
C = rng.standard_normal((100, D)).astype("float32"); C /= np.linalg.norm(C, axis=1, keepdims=True)
def mk(n):
    v = C[rng.integers(0, 100, n)] + 0.35 * rng.standard_normal((n, D)).astype("float32") / np.sqrt(D) * 4
    return (v / np.linalg.norm(v, axis=1, keepdims=True)).astype("float32")
X = mk(N); Q = mk(NQ)
print("python %s | faiss %s | cpu, 1 thread | n %d | dim %d | median of 5 runs of %d queries" % (platform.python_version(), faiss.__version__, N, D, NQ))
def t(f):
    r = []
    for _ in range(5):
        a = time.perf_counter(); f(); r.append(time.perf_counter() - a)
    return sorted(r)[2] * 1000 / NQ
flat = faiss.IndexFlatIP(D); flat.add(X)
print("Flat            %.3f ms/query" % t(lambda: flat.search(Q, K)))
q = faiss.IndexIVFFlat(faiss.IndexFlatIP(D), D, 128, faiss.METRIC_INNER_PRODUCT); q.train(X); q.add(X); q.nprobe = 8
print("IVF nprobe=8    %.3f ms/query" % t(lambda: q.search(Q, K)))
h = faiss.IndexHNSWFlat(D, 16, faiss.METRIC_INNER_PRODUCT); h.hnsw.efConstruction = 100; h.add(X); h.hnsw.efSearch = 64
print("HNSW ef=64      %.3f ms/query" % t(lambda: h.search(Q, K)))
