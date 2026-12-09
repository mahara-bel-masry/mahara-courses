"""Measures retrieval, not vibes: recall at one, recall at three, and mean reciprocal rank, for both
chunkers over the same questions."""
from docs_c4l9 import DOCS, QUESTIONS
from chunk_c4l9 import sentence_chunks, window_chunks
from index_c4l9 import Index


def build(kind):
    items = []
    for doc_id, _topic, text in DOCS:
        chunks = sentence_chunks(text) if kind == "sentence" else window_chunks(text)
        for n, chunk in enumerate(chunks, 1):
            items.append(("%s#%d" % (doc_id, n), chunk))
    return items


def evaluate(kind, k=3):
    items = build(kind)
    idx = Index(items)
    rows, hits1, hits3, rr = [], 0, 0, 0.0
    for qid, question, expected in QUESTIONS:
        got = idx.search(question, k=k)
        docs = [g[0].split("#")[0] for g in got]
        first = docs.index(expected) + 1 if expected in docs else 0
        hits1 += 1 if first == 1 else 0
        hits3 += 1 if first else 0
        rr += (1.0 / first) if first else 0.0
        rows.append((qid, expected, docs, first))
    return {"kind": kind, "chunks": len(items), "hits1": hits1, "hits3": hits3,
            "mrr": rr / len(QUESTIONS), "rows": rows}
