# C2 L4 lab 1: index types on two SYNTHETIC datasets (not text embeddings). Deterministic outputs only (no timings).
import platform, faiss, numpy as np
faiss.omp_set_num_threads(1)
D, N, NQ, K = 384, 20000, 200, 10
rng = np.random.default_rng(7)
def unit(v): return (v / np.linalg.norm(v, axis=1, keepdims=True)).astype("float32")
C = unit(rng.standard_normal((100, D)))
def clustered(n): return unit(C[rng.integers(0, 100, n)] + 1.4 * rng.standard_normal((n, D)) / np.sqrt(D))
def uniform(n): return unit(rng.standard_normal((n, D)))
print("python %s | faiss %s | dim %d | n %d | queries %d | k %d | threads 1" % (platform.python_version(), faiss.__version__, D, N, NQ, K))
for name, mk in (("clustered (100 random centers + noise)", clustered), ("uniform random unit vectors", uniform)):
    X = mk(N); Q = mk(NQ)
    flat = faiss.IndexFlatIP(D); flat.add(X); _, GT = flat.search(Q, K)
    def recall(I): return sum(len(set(a) & set(b)) for a, b in zip(I, GT)) / (NQ * K)
    def size(ix): return len(faiss.serialize_index(ix))
    print("\ndataset: %s" % name)
    print("%-28s %9s %12s" % ("index", "recall@10", "bytes"))
    print("%-28s %9.3f %12d" % ("Flat (exact)", 1.0, size(flat)))
    q = faiss.IndexIVFFlat(faiss.IndexFlatIP(D), D, 128, faiss.METRIC_INNER_PRODUCT); q.train(X); q.add(X)
    for p in (1, 8, 32):
        q.nprobe = p; _, I = q.search(Q, K)
        print("%-28s %9.3f %12d" % ("IVFFlat nlist=128 nprobe=%d" % p, recall(I), size(q)))
    h = faiss.IndexHNSWFlat(D, 16, faiss.METRIC_INNER_PRODUCT); h.hnsw.efConstruction = 100; h.add(X)
    for ef in (16, 64, 256):
        h.hnsw.efSearch = ef; _, I = h.search(Q, K)
        print("%-28s %9.3f %12d" % ("HNSW M=16 efSearch=%d" % ef, recall(I), size(h)))
    pq = faiss.IndexPQ(D, 48, 8, faiss.METRIC_INNER_PRODUCT); pq.train(X); pq.add(X); _, I = pq.search(Q, K)
    print("%-28s %9.3f %12d" % ("PQ m=48 8bit", recall(I), size(pq)))
print("\nformula check (HNSW, faiss wiki: (d*4 + M*2*4) bytes per vector): n*(d*4+M*2*4) = %d vs serialized %d" % (N * (D * 4 + 16 * 2 * 4), size(h)))
print("formula check: Flat bytes = n*dim*4 = %d (the serialized file adds a small header)" % (N * D * 4))
