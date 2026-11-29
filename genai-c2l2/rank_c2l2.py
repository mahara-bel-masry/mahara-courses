# C2 L2: for each question, rank of the best chunk of the right document among all 24 chunks, plus the top 3.
import hashlib, os, sys
import numpy as np, faiss
from sentence_transformers import SentenceTransformer
import ingest_pipeline_c2l2 as m

manifest, docs = m.ingest()
chunks = m.chunk(docs)
texth = {f: hashlib.sha256(m.extract(os.path.join(m.CORPUS, f)).encode("utf-8")).hexdigest()[:12] for f in sorted(os.listdir(m.CORPUS))}
gold_file = {"returns": "returns.pdf", "shipping": "shipping.html", "warranty": "warranty.pdf",
             "payment": "payment.html", "privacy": "privacy.pdf", "support": "support.html"}
model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", device="cpu")
E = model.encode([c[2] for c in chunks], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
idx = faiss.IndexFlatIP(E.shape[1]); idx.add(E)
Q = model.encode([q for q, _ in m.QUESTIONS], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
S, I = idx.search(Q, len(chunks))
ranks = []
for n, ((q, g), s, ii) in enumerate(zip(m.QUESTIONS, S, I), 1):
    gh = texth[gold_file[g]]
    r = next(k for k, j in enumerate(ii, 1) if texth[chunks[j][0]] == gh)
    ranks.append(r)
    top = " ; ".join("%s:%d %.3f" % (chunks[j][0], chunks[j][1], s[k]) for k, j in enumerate(ii[:3]))
    print("Q%d gold %s best gold chunk rank %d of %d | top3: %s" % (n, g, r, len(chunks), top))
print("ranks:", ranks)
print("MRR over chunks: %.3f" % (sum(1.0 / r for r in ranks) / len(ranks)))
print("gold rank 1: %d/8, within 3: %d/8, within 5: %d/8" % (sum(r == 1 for r in ranks), sum(r <= 3 for r in ranks), sum(r <= 5 for r in ranks)))
