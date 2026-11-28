#!/usr/bin/env python3
"""C1 L5 lab: how much does a prompt wobble across repeated runs.

Three configurations, 10 runs each, on the local llama.cpp OpenAI-compatible
server (SmolLM2-135M-Instruct-Q8_0):
  A  wording 1, temperature 1.0
  B  wording 2 (same intent, different words), temperature 1.0
  C  wording 1, temperature 0

For each configuration we report: distinct answers, mean pairwise similarity
(token Jaccard), min/max character length, and the answers themselves.
Nothing here is a judgement of answer quality; it measures dispersion only.
"""
import itertools
import sys

from openai import OpenAI

LOCAL = "http://127.0.0.1:8471/v1"
MODEL = "models/SmolLM2-135M-Instruct-Q8_0.gguf"
RUNS = 10

A = "اكتب في سطر واحد: إيه أهم حاجة تخليك تختار موديل ذكاء اصطناعي لمشروع صغير؟"
B = "لمشروع صغير، إيه اللي يخليك تفضّل موديل ذكاء اصطناعي على غيره؟ اكتب سطر واحد بس."

client = OpenAI(base_url=LOCAL, api_key="local-no-key", timeout=120, max_retries=0)


def ask(prompt, temperature):
    r = client.chat.completions.create(
        model=MODEL, temperature=temperature, max_tokens=60,
        messages=[{"role": "user", "content": prompt}])
    return r.choices[0].message.content.strip(), r.usage.completion_tokens


def jaccard(a, b):
    sa, sb = set(a.split()), set(b.split())
    if not sa and not sb:
        return 1.0
    return len(sa & sb) / len(sa | sb)


def run_config(name, prompt, temperature):
    outs, toks = [], []
    for i in range(RUNS):
        text, n = ask(prompt, temperature)
        outs.append(text)
        toks.append(n)
        print(f"{name} run {i + 1:02d}: {text!r}", flush=True)
    pairs = [jaccard(a, b) for a, b in itertools.combinations(outs, 2)]
    mean_sim = sum(pairs) / len(pairs)
    print(f"{name} summary: runs={RUNS} distinct={len(set(outs))}/{RUNS} "
          f"mean_jaccard={mean_sim:.3f} min_sim={min(pairs):.3f} max_sim={max(pairs):.3f} "
          f"len_min={min(len(o) for o in outs)} len_max={max(len(o) for o in outs)} "
          f"completion_tokens_min={min(toks)} completion_tokens_max={max(toks)}", flush=True)
    return {"name": name, "distinct": len(set(outs)), "mean_sim": mean_sim, "outs": outs,
            "len_min": min(len(o) for o in outs), "len_max": max(len(o) for o in outs),
            "tok_min": min(toks), "tok_max": max(toks)}


print("== C1 L5: prompt stability, 10 runs per configuration", flush=True)
rows = [
    run_config("A temp1.0 wording1", A, 1.0),
    run_config("B temp1.0 wording2", B, 1.0),
    run_config("C temp0.0 wording1", A, 0.0),
]
cross = [jaccard(a, b) for a in rows[0]["outs"] for b in rows[1]["outs"]]
print(f"", flush=True)
print(f"cross-wording similarity (A runs vs B runs, {len(cross)} pairs): "
      f"mean_jaccard={sum(cross)/len(cross):.3f} max={max(cross):.3f} "
      f"pairs_above_0.5={sum(1 for c in cross if c > 0.5)}/{len(cross)}", flush=True)
print("", flush=True)
print("config              distinct  mean_jaccard  len_min  len_max  tok_min  tok_max", flush=True)
for r in rows:
    print(f"{r['name']:<20}{r['distinct']:>7}/10{r['mean_sim']:>14.3f}"
          f"{r['len_min']:>9}{r['len_max']:>9}{r['tok_min']:>9}{r['tok_max']:>9}", flush=True)
print("PASS: lab finished", flush=True)
