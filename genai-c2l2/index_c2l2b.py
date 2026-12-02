# chunk -> embed -> faiss, from docs.jsonl
import json, os, hashlib
import faiss, numpy as np
from sentence_transformers import SentenceTransformer
ROOT = os.path.dirname(os.path.abspath(__file__))
def chunks(docs): return [(d["file"], i, l) for d in docs for i, l in enumerate(x for x in d["text"].split("\n") if x.strip())]
def build(model, ch):
    E = model.encode([c[2] for c in ch], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
    idx = faiss.IndexFlatIP(E.shape[1]); idx.add(E); return idx, E
if __name__ == "__main__":
    docs = [json.loads(l) for l in open(os.path.join(ROOT, "docs.jsonl"), encoding="utf-8")]
    ch = chunks(docs); m = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", device="cpu")
    idx, E = build(m, ch)
    print("docs %d chunks %d dim %d vectors %d" % (len(docs), len(ch), E.shape[1], idx.ntotal))
    print("embeddings sha256 %s" % hashlib.sha256(E.tobytes()).hexdigest())
    faiss.write_index(idx, os.path.join(ROOT, "index.faiss"))
