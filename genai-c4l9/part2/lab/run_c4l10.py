"""Runs the generation + citation check over the same ten questions and the same corpus as 4.9.

No network, no account, no model: the generator is the declared simulation in gen_c4l10.py.
"""
import json
from docs_c4l9 import DOCS, QUESTIONS
from chunk_c4l9 import sentence_chunks
from index_c4l9 import Index, tokenize
from gen_c4l10 import SimGenerator, NUMBER_DRIFT, ABSENT
from cites_c4l10 import check

THRESHOLDS = (0.4, 0.6, 0.8)

items = []
for doc_id, topic, text in DOCS:
    for ch in sentence_chunks(text):
        items.append((doc_id, ch))
index = Index(items)
gen = SimGenerator()


def search_chunks(query, k=3):
    scores = index.bm25.get_scores(tokenize(query))
    order = sorted(range(len(items)), key=lambda i: scores[i], reverse=True)[:k]
    return [items[i] for i in order]


print("generator: %s" % gen.name)
print("index: local bm25 | chunks %d | questions %d" % (len(items), len(QUESTIONS)))
print("")

rows = []
tot_sent = 0
tot_bad = 0
blocked = dict((t, 0) for t in THRESHOLDS)
false_block = dict((t, 0) for t in THRESHOLDS)
for qid, q, expected in QUESTIONS:
    chunks = search_chunks(q, k=3)
    sents, src = gen.generate(qid, q, chunks)
    tot_sent += len(sents)
    made_up = sum(1 for s in src if s is None)
    tot_bad += made_up
    row = {"qid": qid, "sentences": len(sents), "made_up": made_up, "thr": {}}
    for t in THRESHOLDS:
        res, blk = check(sents, chunks, t)
        if blk:
            blocked[t] += 1
        for s, s_src in zip(sents, src):
            if s_src is not None:
                r = [x for x in res if x["sentence"] == s][0]
                if not r["ok"]:
                    false_block[t] += 1
        row["thr"]["%.1f" % t] = {"blocked": blk,
                                  "min_support": round(min(x["support"] for x in res), 3)}
    rows.append(row)
    print("%s sentences %d | made up %d | min support %s" % (
        qid, len(sents), made_up,
        " ".join("%.1f:%.3f" % (t, row["thr"]["%.1f" % t]["min_support"]) for t in THRESHOLDS)))

print("")
print("replies %d | sentences %d | sentences with no source %d (%d number drift, %d absent)" % (
    len(QUESTIONS), tot_sent, tot_bad, len(NUMBER_DRIFT), len(ABSENT)))
for t in THRESHOLDS:
    print("threshold %.1f: replies blocked %d of %d | correct sentences that would also fail %d" % (
        t, blocked[t], len(QUESTIONS), false_block[t]))
json.dump({"rows": rows, "sentences": tot_sent, "made_up": tot_bad,
           "blocked": dict((str(t), blocked[t]) for t in THRESHOLDS),
           "false_block": dict((str(t), false_block[t]) for t in THRESHOLDS)},
          open("logs/run_c4l10.json", "w"), indent=1)
