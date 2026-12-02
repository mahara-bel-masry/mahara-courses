# top-4 chunks for the shampoo question: score vs correctness
import os
from sentence_transformers import SentenceTransformer
from ingest_c2l2b import ingest, extract, CORPUS
from index_c2l2b import chunks, build
names = sorted(os.listdir(CORPUS)); _, docs = ingest(names)
ch = chunks(docs)
m = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", device="cpu")
idx, _ = build(m, ch)
Q = m.encode(["أحط الشامبو في الشنطة اللي معايا"], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
S, I = idx.search(Q, 4)
for s, j in zip(S[0], I[0]):
    print("%.3f | %s line %d | %s" % (s, ch[j][0], ch[j][1], ch[j][2][:60]))
