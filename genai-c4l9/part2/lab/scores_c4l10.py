"""How much each check catches on its own, and what the two together do.

Same ten questions, same corpus, same simulated generator as run_c4l10.py.
"""
import json
from docs_c4l9 import DOCS, QUESTIONS
from chunk_c4l9 import sentence_chunks
from index_c4l9 import Index, tokenize
from gen_c4l10 import SimGenerator
from cites_c4l10 import check, best_support
from num_c4l10 import numbers_in, numbers_ok

T = 0.6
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


made_up = correct = 0
w_catch = n_catch = both_catch = 0
w_false = n_false = both_false = 0
blocked_words = blocked_both = 0
fixed_catch = fixed_false = blocked_fixed = 0
detail = []
for qid, q, expected in QUESTIONS:
    chunks = search_chunks(q, k=3)
    sents, src = gen.generate(qid, q, chunks)
    res, _ = check(sents, chunks, T)
    reply_words_bad = reply_both_bad = reply_fixed_bad = False
    for r, s_src in zip(res, src):
        sc, doc = best_support(r["sentence"], chunks)
        chunk_text = dict((d, t) for d, t in chunks).get(doc, "")
        ok_words = r["ok"]
        ok_num = numbers_ok(r["sentence"], chunk_text)
        ok_num_any = any(numbers_ok(r["sentence"], t) for _d, t in chunks)
        ok_both = ok_words and ok_num
        if s_src is None:
            made_up += 1
            w_catch += (not ok_words)
            n_catch += (not ok_num)
            both_catch += (not ok_both)
            fixed_catch += (not (ok_words and ok_num_any))
            if not ok_words or not ok_num:
                detail.append("caught %s words=%s numbers=%s support=%.3f %r" % (
                    qid, not ok_words, not ok_num, sc, r["sentence"][:70]))
        else:
            correct += 1
            fixed_false += (not (ok_words and ok_num_any))
            w_false += (not ok_words)
            n_false += (not ok_num)
            both_false += (not ok_both)
            if not ok_num:
                detail.append("numbers flagged a correct sentence %s %r numbers=%s" % (
                    qid, r["sentence"][:70], numbers_in(r["sentence"])))
        reply_words_bad = reply_words_bad or (not ok_words)
        reply_both_bad = reply_both_bad or (not ok_both)
        reply_fixed_bad = 'reply_fixed_bad' in dir() and reply_fixed_bad or (not (ok_words and ok_num_any))
    blocked_words += reply_words_bad
    blocked_both += reply_both_bad
    blocked_fixed += reply_fixed_bad

comps = 0
for qid, q, expected in QUESTIONS:
    chunks = search_chunks(q, k=3)
    sents, src = gen.generate(qid, q, chunks)
    comps += len(sents) * len(chunks)
print("comparisons: sentences per reply times retrieved chunks | total %d over %d replies" % (
    comps, len(QUESTIONS)))
print("if retrieved chunks were 10: %d comparisons over %d replies (25 sentences x 10)" % (
    25 * 10, len(QUESTIONS)))
print("threshold %.1f | replies %d | sentences %d | sentences with no source %d" % (
    T, len(QUESTIONS), made_up + correct, made_up))
print("")
print("words only:  caught %d of %d made-up sentences | flagged %d of %d correct sentences | replies blocked %d" % (
    w_catch, made_up, w_false, correct, blocked_words))
print("numbers only: caught %d of %d made-up sentences | flagged %d of %d correct sentences" % (
    n_catch, made_up, n_false, correct))
print("both:        caught %d of %d made-up sentences | flagged %d of %d correct sentences | replies blocked %d" % (
    both_catch, made_up, both_false, correct, blocked_both))
print("numbers on any retrieved chunk: caught %d of %d | flagged %d of %d correct | replies blocked %d" % (
    fixed_catch, made_up, fixed_false, correct, blocked_fixed))
print("")
for d in detail:
    print("  " + d)
json.dump({"made_up": made_up, "correct": correct, "words_caught": w_catch, "numbers_caught": n_catch,
           "both_caught": both_catch, "words_false": w_false, "numbers_false": n_false,
           "both_false": both_false, "blocked_words": blocked_words, "blocked_both": blocked_both, "fixed_caught": fixed_catch,
           "fixed_false": fixed_false, "blocked_fixed": blocked_fixed},
          open("logs/scores_c4l10.json", "w"), indent=1)
