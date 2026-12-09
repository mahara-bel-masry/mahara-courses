"""Builds both chunkers, indexes them, and prints one row per question plus the counts the lesson
quotes. No network, no account, no model."""
import json
from docs_c4l9 import DOCS, QUESTIONS
from chunk_c4l9 import sentences
from eval_c4l9 import evaluate

print("index: local bm25 | no network | no account")
print("")

total_sentences = sum(len(sentences(t)) for _, _, t in DOCS)
print("documents %d | sentences %d | questions %d" % (len(DOCS), total_sentences, len(QUESTIONS)))
print("")

results = {}
for kind in ("sentence", "window"):
    r = evaluate(kind)
    results[kind] = r
    print("%s chunking: chunks %d | recall at one %d of %d | recall at three %d of %d | mrr %.3f" % (
        kind, r["chunks"], r["hits1"], len(QUESTIONS), r["hits3"], len(QUESTIONS), r["mrr"]))
    for qid, expected, docs, first in r["rows"]:
        print("  %s expected=%s got=%s first=%d" % (qid, expected, ",".join(docs), first))
    print("")

a, b = results["sentence"], results["window"]
print("sentence minus window: recall at one %+d | recall at three %+d | mrr %+.3f" % (
    a["hits1"] - b["hits1"], a["hits3"] - b["hits3"], a["mrr"] - b["mrr"]))
print("chunks added by sentence chunking: %d" % (a["chunks"] - b["chunks"]))
json.dump(results, open("logs/run_c4l9.json", "w"), indent=1)
