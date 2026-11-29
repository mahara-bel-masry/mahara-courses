# C2 L3 lab 2: for each fixed-400 chunk, how many tokens, and does the model see the whole answer sentence?
import sys
sys.argv = sys.argv[:1]
from chunk_compare_c2l3 import DOCS, QUESTIONS, METHODS, SentenceTransformer
import importlib.metadata as md
model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", device="cpu")
L = model.max_seq_length
print("sentence-transformers %s | max_seq_length %d tokens" % (md.version("sentence-transformers"), L))
print()
print("token counts per chunk, by method (tokenizer of the model, special tokens included):")
print("%-20s %6s %8s %8s %12s" % ("method", "chunks", "min_tok", "max_tok", "over_limit"))
for name, fn in METHODS:
    ts = [len(model.tokenizer(t)["input_ids"]) for d, s in DOCS.items() for t in fn(s)]
    print("%-20s %6d %8d %8d %12d" % (name, len(ts), min(ts), max(ts), sum(1 for x in ts if x > L)))
print()
print("fixed-400: for every question, the chunk that contains the answer sentence")
print("%-4s %-9s %10s %22s" % ("Q", "doc", "chunk_tok", "answer_inside_first_128"))
fn = dict(METHODS)["fixed-400"]
for k, (q, gd, gi) in enumerate(QUESTIONS):
    gs = DOCS[gd][gi]
    for t in fn(DOCS[gd]):
        if gs in t:
            n = len(model.tokenizer(t)["input_ids"])
            pre = t[:t.index(gs) + len(gs)]
            need = len(model.tokenizer(pre)["input_ids"]) - 1
            print("Q%02d  %-9s %10d %22s" % (k + 1, gd, n, "yes" if need <= L else "no (ends at token %d)" % need))
            break
    else:
        print("Q%02d  %-9s %10s %22s" % (k + 1, gd, "-", "no chunk holds it"))
