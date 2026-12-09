"""Why the one failing question flips between the two chunkers.

Prints, for Q4 only, the top four chunks in each mode with their scores, and then the per-term
contribution for the two chunks that matter. Every number the lesson quotes about the flip comes
from this file's output; nothing here is typed by hand.
"""
from docs_c4l9 import DOCS, QUESTIONS
from chunk_c4l9 import sentence_chunks, window_chunks
from index_c4l9 import Index, tokenize

QID = "Q4"
query = [q for q in QUESTIONS if q[0] == QID][0][1]
qt = tokenize(query)

import inspect
_sp = inspect.signature(sentence_chunks).parameters
_wp = inspect.signature(window_chunks).parameters
print("sentence chunker: size %d sentences, overlap %d sentence(s)" % (_sp["size"].default, _sp["overlap"].default))
print("window chunker: size %d words, overlap %d words" % (_wp["size"].default, _wp["overlap"].default))
print("")
print("question %s: %s" % (QID, query))
print("query terms after stop words: %s" % ", ".join(qt))
print("")

for kind, fn in (("sentence", sentence_chunks), ("window", window_chunks)):
    items = []
    for did, topic, text in DOCS:
        for j, c in enumerate(fn(text), 1):
            items.append(("%s#%d" % (did, j), c))
    idx = Index(items)
    bm = idx.bm25
    print("%s chunking: chunks %d | average chunk length %.2f tokens" % (kind, len(items), bm.avgdl))
    for cid, score in idx.search(query, k=4):
        print("  %-6s %.3f" % (cid, score))
    for cid in ("D4#1", "D5#3", "D5#1"):
        ids = [x[0] for x in items]
        if cid not in ids:
            continue
        k = ids.index(cid)
        toks = idx.tokens[k]
        dl = len(toks)
        print("  %s length %d tokens | tf %s" % (cid, dl, {t: toks.count(t) for t in qt}))
        total = 0.0
        for t in qt:
            tf = toks.count(t)
            if not tf:
                continue
            idf = bm.idf.get(t, 0.0)
            denom = tf + bm.k1 * (1 - bm.b + bm.b * dl / bm.avgdl)
            part = idf * tf * (bm.k1 + 1) / denom
            total += part
            print("    %-8s idf %.3f -> %.3f" % (t, idf, part))
        print("    total %.3f" % total)
    print("")

# the four numbers the lesson quotes about the flip, computed here rather than in the text
sen = {}
win = {}
for kind, fn, bag in (("sentence", sentence_chunks, sen), ("window", window_chunks, win)):
    items = []
    for did, topic, text in DOCS:
        for j, c in enumerate(fn(text), 1):
            items.append(("%s#%d" % (did, j), c))
    idx = Index(items)
    for cid, score in idx.search(query, k=len(items)):
        bag[cid] = score
print("sentence mode: D5 first %.3f | D4 second %.3f | gap %.3f" % (sen["D5#3"], sen["D4#1"], sen["D5#3"] - sen["D4#1"]))
print("window mode:   D4 first %.3f | D5 second %.3f | gap %.3f" % (win["D4#1"], win["D5#1"], win["D4#1"] - win["D5#1"]))
print("drop when the chunk grew: D5 %.3f | D4 %.3f" % (sen["D5#3"] - win["D5#1"], sen["D4#1"] - win["D4#1"]))
# how much text the sentence chunker stores, because of the one-sentence overlap
tot_w = tot_s = tot_tw = tot_tt = 0
per_doc = []
for did, topic, text in DOCS:
    w = len(text.split())
    st = sum(len(c.split()) for c in sentence_chunks(text))
    tw = len(tokenize(text))
    tt = sum(len(tokenize(c)) for c in sentence_chunks(text))
    tot_w += w; tot_s += st; tot_tw += tw; tot_tt += tt
    per_doc.append("%s %.2f" % (did, st / float(w)))
print("storage with one-sentence overlap: words %d stored %d (%.2f times) | tokens %d stored %d (%.2f times)" % (
    tot_w, tot_s, tot_s / float(tot_w), tot_tw, tot_tt, tot_tt / float(tot_tw)))
print("per document: %s" % " | ".join(per_doc))
print("note: D4 holds the word cash only. It does not hold courier, arrives or pay in either mode.")
