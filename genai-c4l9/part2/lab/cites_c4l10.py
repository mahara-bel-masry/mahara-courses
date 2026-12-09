"""The check that runs after the generator, before anything is shown to a person.

For every sentence in the reply: take its content words, find the retrieved chunk that shares the most of
them, and call the sentence supported when that share reaches the threshold. A reply with one unsupported
sentence is blocked.

This is a lexical check and it is meant to be: the lesson measures exactly what it can and cannot catch.
"""

from index_c4l9 import tokenize


def support(sentence, chunk_text):
    s = set(tokenize(sentence))
    if not s:
        return 0.0
    c = set(tokenize(chunk_text))
    return len(s & c) / float(len(s))


def best_support(sentence, chunks):
    best_score, best_doc = 0.0, None
    for doc_id, text in chunks:
        sc = support(sentence, text)
        if sc > best_score:
            best_score, best_doc = sc, doc_id
    return best_score, best_doc


def check(sentences, chunks, threshold=0.6):
    rows = []
    for s in sentences:
        sc, doc = best_support(s, chunks)
        rows.append({"sentence": s, "support": sc, "doc": doc, "ok": sc >= threshold})
    blocked = any(not r["ok"] for r in rows)
    return rows, blocked
