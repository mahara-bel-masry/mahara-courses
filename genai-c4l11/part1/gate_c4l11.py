"""4.11 lab: the gate. One baseline, three deliberate changes, and a measured noise band.

Everything here runs on the same corpus, the same fifty labelled cases and the same judge as 4.10.
Nothing is estimated: every number in the lesson comes out of this file's logs.

Configs
  base    chunk 2 sentences / overlap 1, k=3, threshold 0.60   the shipped 4.10 setting
  chunk3  chunk 3 sentences / overlap 1, k=3, threshold 0.60   bigger chunks
  k5      chunk 2 / overlap 1, k=5, threshold 0.60             more chunks retrieved
  th70    chunk 2 / overlap 1, k=3, threshold 0.70             stricter threshold

Noise
  the baseline is run five more times with the chunk list shuffled (seeded). BM25 scores do not
  change; the order ties are broken in does. That is a real source of run-to-run movement, and the
  spread it produces is the band a diff has to beat before it means anything.

Outputs: logs/run_c4l11.log, logs/run_c4l11.json, logs/scores_c4l11.log, logs/scores_c4l11.json
"""

import json
import os
import random

from cases_c4l10 import CASES
from corpus_c4l10 import QUESTIONS, Index, build_items, sentence_chunks
from judge_c4l10 import judge

OUT = "logs"
CONFIGS = [
    ("base", dict(size=2, overlap=1, k=3, threshold=0.60)),
    ("chunk3", dict(size=3, overlap=1, k=3, threshold=0.60)),
    ("k5", dict(size=2, overlap=1, k=5, threshold=0.60)),
    ("th70", dict(size=2, overlap=1, k=3, threshold=0.70)),
]


def items_for(size, overlap, order=None):
    items = []
    for doc_id, _topic, text in [(d, t, x) for d, t, x in __import__("corpus_c4l10").DOCS]:
        for c in sentence_chunks(text, size=size, overlap=overlap):
            items.append((doc_id, c))
    if order is not None:
        rnd = random.Random(order)
        items = items[:]
        rnd.shuffle(items)
    return items


def chunks_for(case, index, k):
    question = [q for q in QUESTIONS if q[0] == case["qid"]][0][1]
    chunks = list(index.search(question, k=k))
    if case.get("doc"):
        chunks += [it for it in index.items if it[0] == case["doc"]]
    seen, uniq = set(), []
    for doc_id, text in chunks:
        if (doc_id, text) not in seen:
            seen.add((doc_id, text))
            uniq.append((doc_id, text))
    return question, uniq


def run_config(name, cfg, order=None):
    items = items_for(cfg["size"], cfg["overlap"], order)
    index = Index(items)
    rows = []
    for case in CASES:
        question, chunks = chunks_for(case, index, cfg["k"])
        v = judge(case["sentence"], chunks, cfg["threshold"])
        rows.append({"id": case["id"], "cls": case["cls"], "label": case["label"],
                     "support": v["support"], "verdict": bool(v["C"]),
                     "chunks": [d for d, _ in chunks]})
    return {"name": name, "cfg": cfg, "order": order, "items": len(items), "rows": rows}


def totals(rows):
    sup = [r for r in rows if r["label"]]
    uns = [r for r in rows if not r["label"]]
    caught = sum(1 for r in uns if not r["verdict"])
    fa = sum(1 for r in sup if not r["verdict"])
    kept = sum(1 for r in sup if r["verdict"])
    n = len(rows)
    return {"cases": n, "supported": len(sup), "unsupported": len(uns),
            "caught": caught, "false_alarms": fa, "kept": kept,
            "accuracy": round((caught + kept) / n, 3),
            "recall": round(caught / len(uns), 3) if uns else 0.0,
            "specificity": round(kept / len(sup), 3) if sup else 0.0}


def per_class(rows):
    out = {}
    for r in rows:
        d = out.setdefault(r["cls"], {"n": 0, "caught": 0, "blocked": 0, "supported": 0})
        d["n"] += 1
        if not r["verdict"]:
            d["blocked"] += 1
        if r["label"]:
            d["supported"] += 1
        if not r["label"] and not r["verdict"]:
            d["caught"] += 1
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    runs = [run_config(n, c) for n, c in CONFIGS]
    base = runs[0]
    bt = totals(base["rows"])
    bpc = per_class(base["rows"])

    # noise: same config, five shuffled chunk orders
    noise = []
    for seed in (11, 23, 37, 41, 59):
        r = run_config("base-order-%d" % seed, CONFIGS[0][1], order=seed)
        t = totals(r["rows"])
        flips = sum(1 for a, b in zip(base["rows"], r["rows"]) if a["verdict"] != b["verdict"])
        noise.append({"seed": seed, "totals": t, "flips": flips, "rows": r["rows"]})

    # diff against the baseline for each change
    diffs = []
    for r in runs[1:]:
        t = totals(r["rows"])
        pc = per_class(r["rows"])
        improved, regressed = [], []
        for a, b in zip(base["rows"], r["rows"]):
            if a["verdict"] == b["verdict"]:
                continue
            right_a = (a["label"] and a["verdict"]) or ((not a["label"]) and (not a["verdict"]))
            right_b = (b["label"] and b["verdict"]) or ((not b["label"]) and (not b["verdict"]))
            if right_b and not right_a:
                improved.append({"id": a["id"], "cls": a["cls"], "label": a["label"]})
            elif right_a and not right_b:
                regressed.append({"id": a["id"], "cls": a["cls"], "label": a["label"]})
        moved = [abs(a["support"] - b["support"]) for a, b in zip(base["rows"], r["rows"])]
        support_changed = sum(1 for m in moved if m > 0.05)
        max_move = round(max(moved), 3) if moved else 0.0
        diffs.append({"name": r["name"], "cfg": r["cfg"], "items": r["items"], "totals": t,
                      "support_changed": support_changed, "max_support_move": max_move,
                      "per_class": pc, "improved": improved, "regressed": regressed,
                      "d_accuracy": round(t["accuracy"] - bt["accuracy"], 3),
                      "d_recall": round(t["recall"] - bt["recall"], 3),
                      "d_false_alarms": t["false_alarms"] - bt["false_alarms"]})

    json.dump({"configs": CONFIGS, "runs": runs,
               "noise": [{"seed": n["seed"], "totals": n["totals"], "flips": n["flips"]} for n in noise],
               "diffs": diffs}, open(os.path.join(OUT, "run_c4l11.json"), "w"), ensure_ascii=False, indent=1)

    L = []
    L.append("gate 4.11 | corpus 8 docs | cases %d (supported %d, unsupported %d)"
             % (bt["cases"], bt["supported"], bt["unsupported"]))
    L.append("")
    L.append("configs (chunk sentences / overlap, k, threshold)")
    for r in runs:
        c = r["cfg"]
        t = totals(r["rows"])
        L.append("%-7s %d/%d k=%d th=%.2f | chunks %d | caught %d | false alarms %d | kept %d | accuracy %.3f | recall %.3f | specificity %.3f"
                 % (r["name"], c["size"], c["overlap"], c["k"], c["threshold"], r["items"],
                    t["caught"], t["false_alarms"], t["kept"], t["accuracy"], t["recall"], t["specificity"]))
    L.append("")
    L.append("baseline per class (blocked of n; caught only counts the unsupported classes)")
    for cls in ("VERBATIM", "PARAPHRASE", "NUMBERS_OK", "DRIFT", "ABSENT", "FLIP", "WRONG_DOC", "DROP_COND"):
        d = bpc.get(cls, {"n": 0, "caught": 0, "blocked": 0, "supported": 0})
        kind = "supported" if d["supported"] else "unsupported"
        L.append("  %-11s %-11s blocked %d of %d | caught %d of %d" % (cls, kind, d["blocked"], d["n"], d["caught"], d["n"]))
    L.append("")
    L.append("diff against the baseline")
    for d in diffs:
        L.append("%-7s accuracy %.3f (%+.3f) | recall %.3f (%+.3f) | false alarms %d (%+d) | improved %d | regressed %d | support moved >0.05 in %d cases, max %.3f"
                 % (d["name"], d["totals"]["accuracy"], d["d_accuracy"], d["totals"]["recall"],
                    d["d_recall"], d["totals"]["false_alarms"], d["d_false_alarms"],
                    len(d["improved"]), len(d["regressed"]), d["support_changed"], d["max_support_move"]))
        for it in d["improved"]:
            L.append("    improved %s %s %s" % (it["id"], it["cls"], "supported" if it["label"] else "unsupported"))
        for it in d["regressed"]:
            L.append("    regressed %s %s %s" % (it["id"], it["cls"], "supported" if it["label"] else "unsupported"))
    L.append("")
    L.append("how close the baseline cases sit to the threshold 0.60")
    for band in (0.02, 0.05, 0.10):
        near = [r for r in base["rows"] if abs(r["support"] - 0.60) <= band]
        L.append("  within +-%.2f: %d of %d cases" % (band, len(near), len(base["rows"])))
    L.append("  exactly 0.600: %d cases" % sum(1 for r in base["rows"] if abs(r["support"] - 0.60) < 1e-9))
    L.append("")
    L.append("noise: baseline rerun with a shuffled chunk order (BM25 ties break differently)")
    accs = [n["totals"]["accuracy"] for n in noise]
    recs = [n["totals"]["recall"] for n in noise]
    for n in noise:
        L.append("  seed %-3d accuracy %.3f | recall %.3f | caught %d | false alarms %d | cases whose verdict flipped %d"
                 % (n["seed"], n["totals"]["accuracy"], n["totals"]["recall"],
                    n["totals"]["caught"], n["totals"]["false_alarms"], n["flips"]))
    L.append("  baseline accuracy %.3f | shuffled runs min %.3f max %.3f spread %.3f | mean %.3f"
             % (bt["accuracy"], min(accs), max(accs), round(max(accs) - min(accs), 3), round(sum(accs) / len(accs), 3)))
    L.append("  baseline recall %.3f | shuffled runs min %.3f max %.3f spread %.3f"
             % (bt["recall"], min(recs), max(recs), round(max(recs) - min(recs), 3)))
    flips = [n["flips"] for n in noise]
    L.append("  verdict flips per run: %s (max %d of %d cases)" % (flips, max(flips), bt["cases"]))
    L.append("")
    open(os.path.join(OUT, "run_c4l11.log"), "w", encoding="utf8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
