# C2 L4 lab 2: metadata filtering and updates on the real 60-sentence Arabic corpus (same docs/questions as C2 L3).
import platform, faiss, numpy as np
from sentence_transformers import SentenceTransformer
from chunk_compare_c2l3 import DOCS, QUESTIONS
faiss.omp_set_num_threads(1)
print("python %s | faiss %s | model paraphrase-multilingual-MiniLM-L12-v2 | docs %d | sentences %d | questions %d" % (platform.python_version(), faiss.__version__, len(DOCS), sum(len(v) for v in DOCS.values()), len(QUESTIONS)))
m = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", device="cpu")
rows = [(d, i, s) for d, ss in DOCS.items() for i, s in enumerate(ss)]
E = m.encode([s for _, _, s in rows], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
Qv = m.encode([q for q, _, _ in QUESTIONS], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
ix = faiss.IndexFlatIP(E.shape[1]); ix.add(E)
gold = [next(n for n, (d, i, s) in enumerate(rows) if d == gd and i == gi) for _, gd, gi in QUESTIONS]
K = 3
print("\n== filtering: the user is allowed to see only ONE document; filter = gold doc of each question (best case for the filter) ==")
# unfiltered
_, I = ix.search(Qv, K)
print("no filter: gold sentence in top-%d for %d/12" % (K, sum(g in r for g, r in zip(gold, I))))
# post-filter: search top-K then drop rows outside the allowed doc
ret = hit = 0
for (q, gd, gi), g, qv in zip(QUESTIONS, gold, Qv):
    _, r = ix.search(qv[None], K); keep = [n for n in r[0] if rows[n][0] == gd]
    ret += len(keep); hit += g in keep
print("post-filter (search k=%d, then drop): average results kept %.2f of %d, gold found %d/12" % (K, ret / 12, K, hit))
zero = 0
for (q, gd, gi), qv in zip(QUESTIONS, Qv):
    _, r = ix.search(qv[None], K)
    zero += sum(1 for n in r[0] if rows[n][0] == gd) == 0
print("post-filter questions where every result was dropped: %d/12" % zero)
ret = hit = 0
for (q, gd, gi), g, qv in zip(QUESTIONS, gold, Qv):
    ids = np.array([n for n, (d, _, _) in enumerate(rows) if d == gd], dtype="int64")
    sel = faiss.IDSelectorBatch(ids); p = faiss.SearchParameters(); p.sel = sel
    _, r = ix.search(qv[None], K, params=p); keep = [n for n in r[0] if n >= 0]
    ret += len(keep); hit += g in keep
print("pre-filter (IDSelector inside the search): average results %.2f of %d, gold found %d/12" % (ret / 12, K, hit))
print("allowed doc has 10 sentences, so a pre-filter can always fill k=%d" % K)
print("\n== updates ==")
d = E.shape[1]
def tryit(name, f):
    try: print("%-34s -> %s" % (name, f()))
    except Exception as e: print("%-34s -> error: %s" % (name, str(e).strip().splitlines()[-1].split(" at ")[0][:120]))
flat2 = faiss.IndexFlatIP(d); flat2.add(E)
def flat_rm():
    n = flat2.remove_ids(np.array([0], dtype="int64")); _, r = flat2.search(E[1:2], 1)
    return "removed %d, ntotal %d; the vector that had id 1 now comes back as id %d" % (n, flat2.ntotal, r[0][0])
tryit("Flat remove_ids([0])", flat_rm)
idmap = faiss.IndexIDMap2(faiss.IndexFlatIP(d)); idmap.add_with_ids(E, np.arange(len(rows)).astype("int64"))
tryit("IDMap2(Flat) remove_ids([0])", lambda: "removed %d, ntotal %d (ids of the others stay)" % (idmap.remove_ids(np.array([0], dtype="int64")), idmap.ntotal))
hn = faiss.IndexHNSWFlat(d, 16, faiss.METRIC_INNER_PRODUCT); hn.add(E)
tryit("HNSW remove_ids([0])", lambda: hn.remove_ids(np.array([0], dtype="int64")))
iv = faiss.IndexIVFFlat(faiss.IndexFlatIP(d), d, 4, faiss.METRIC_INNER_PRODUCT); iv.train(E); iv.add(E)
tryit("IVFFlat remove_ids([0])", lambda: "removed %d, ntotal %d" % (iv.remove_ids(np.array([0], dtype="int64")), iv.ntotal))
print("\n== stale vector: sentence 6 of returns changes from 7 days to 14 days; text updated, vector not ==")
g = gold[1]; q = Qv[1:2]
def rank_of(ix_, vec, row):
    _, r = ix_.search(vec, len(rows)); return int(list(r[0]).index(row)) + 1
print("question: %s" % QUESTIONS[1][0])
print("rank of the sentence's row before the edit: %d" % rank_of(ix, q, g))
new = "الفلوس بترجع على نفس وسيلة الدفع خلال 14 يوم عمل بعد ما المخزن يستلم المنتج."
nv = m.encode([new], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
print("text updated in the store, vector NOT re-embedded: the index still holds the vector of the old text, so retrieval is unchanged (rank %d)" % rank_of(ix, q, g))
print("cosine(old vector, new vector) = %.4f" % float((E[g] * nv[0]).sum()))
idmap2 = faiss.IndexIDMap2(faiss.IndexFlatIP(d)); idmap2.add_with_ids(E, np.arange(len(rows)).astype("int64"))
idmap2.remove_ids(np.array([g], dtype="int64")); idmap2.add_with_ids(nv, np.array([g], dtype="int64"))
_, r = idmap2.search(q, len(rows)); print("after remove_ids + add_with_ids on IDMap2(Flat): rank of id %d is %d, ntotal %d" % (g, list(r[0]).index(g) + 1, idmap2.ntotal))
