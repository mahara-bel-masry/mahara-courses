# C2 L3 lab 3: show real chunks and top-1 results so the numbers can be read with the eyes
import sys
sys.argv = sys.argv[:1]
import numpy as np, faiss
from chunk_compare_c2l3 import DOCS, QUESTIONS, METHODS, SentenceTransformer
model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", device="cpu")
M = dict(METHODS)
print("doc lengths in characters (sentences joined by one space):")
for d, s in DOCS.items():
    print("%-9s %4d" % (d, len(" ".join(s))))
print()
print("fixed-100 chunks of the doc 'returns' (| marks the chunk edges):")
for i, t in enumerate(M["fixed-100"](DOCS["returns"])):
    print("%d | %s |" % (i + 1, t))
print()
print("3-sentence-groups chunks of the doc 'returns':")
for i, t in enumerate(M["3-sentence-groups"](DOCS["returns"])):
    print("%d | %s |" % (i + 1, t))
print()
Q = model.encode([q for q, _, _ in QUESTIONS], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
for name in ["fixed-200", "by-sentence", "3-sentence-groups"]:
    chunks = [(d, t) for d, s in DOCS.items() for t in M[name](s)]
    E = model.encode([t for _, t in chunks], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
    ix = faiss.IndexFlatIP(E.shape[1]); ix.add(E)
    S, I = ix.search(Q, 1)
    print("top-1 chunk for Q02 and Q12 with %s:" % name)
    for k in (1, 11):
        c = chunks[I[k][0]]
        print("Q%02d score %.3f doc %s | %s |" % (k + 1, S[k][0], c[0], c[1]))
    print()
