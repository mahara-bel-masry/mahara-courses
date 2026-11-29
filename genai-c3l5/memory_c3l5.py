#!/usr/bin/env python3
"""C3 L5 lab: agent memory with a fixed context cap.
Part [R]: mechanics. 40 scripted turns, three planted facts. Policies: full history, trim to a cap,
rolling summary under a cap. Summarizer in part [R] is a scripted rule (no model).
Part [L]: the same rolling summary with SmolLM2-135M-Instruct-Q8_0 as the summarizer (temperature 0).
Token counts: tiktoken cl100k_base. This measures THIS script and THIS small model only.
Run: venv312/bin/python smoke/memory_c3l5.py logs/smoke-memory-c3l5-runN.log
"""
import sys, platform
from importlib.metadata import version
import tiktoken
ENC = tiktoken.get_encoding("cl100k_base")
def tok(s): return len(ENC.encode(s))
CAP, SUMCAP, KEEP_MIN = 500, 150, 2          # context cap, summary cap (tokens), always keep last 2 messages
FACTS = {"order": "A-4417", "city": "Tanta", "time": "after 6 PM"}
FILL = ["What are your opening hours on Friday?", "Do you sell gift cards?", "Can I pay by card at the door?",
        "How long does a refund usually take?", "Is there a size chart for the blue jacket?",
        "Do you ship the jacket in black too?", "What is the return window for sale items?",
        "Can I change the colour before it ships?", "Do you have a phone number for support?",
        "Is the packaging recyclable?"]
def script():
    t = []
    for i in range(1, 41):
        if i == 2: u = "My order number is A-4417, please keep it in mind."
        elif i == 5: u = "I live in Tanta, so deliver there."
        elif i == 9: u = "Deliver only after 6 PM, I am at work before that."
        else: u = FILL[(i * 3) % len(FILL)] + f" (question {i})"
        a = f"Thanks for asking about turn {i}. A support agent will check this and answer you with the details soon."
        t.append((u, a))
    return t
def ctx_text(summary, recent):
    s = "SYSTEM: you are a support agent.\n"
    if summary: s += "SUMMARY: " + summary + "\n"
    return s + "\n".join(f"{r}: {t}" for r, t in recent)
def present(text): return {k: (v in text) for k, v in FACTS.items()}
def rule_sum(old, folded):
    add = " | ".join(" ".join(t.split()[:12]) for r, t in folded if r == "user")
    s = (old + " | " + add) if old else add
    ids = ENC.encode(s)
    return ENC.decode(ids[-SUMCAP:]) if len(ids) > SUMCAP else s   # keep the newest tokens
def rule_pin(old, folded):
    add = " | ".join(t for r, t in folded if r == "user" and "?" not in t)   # keep user statements, drop questions
    s = (old + " | " + add) if (old and add) else (old or add)
    ids = ENC.encode(s)
    return ENC.decode(ids[-SUMCAP:]) if len(ids) > SUMCAP else s
def run(policy, summarizer, log):
    summary, recent, calls, hist = "", [], 0, []
    maxc = 0; rows = []
    for i, (u, a) in enumerate(script(), 1):
        recent += [("user", u), ("assistant", a)]; hist += [("user", u), ("assistant", a)]
        if policy == "full": text = ctx_text("", hist)
        elif policy == "trim":
            while tok(ctx_text("", recent)) > CAP and len(recent) > KEEP_MIN: recent.pop(0)
            text = ctx_text("", recent)
        else:
            folded = []
            while tok(ctx_text(summary, recent)) > CAP and len(recent) > KEEP_MIN:
                folded.append(recent.pop(0))
                if len(folded) >= 2 and tok(ctx_text(summary, recent)) <= CAP: break
            if folded:
                summary = summarizer(summary, folded); calls += 1
                while tok(ctx_text(summary, recent)) > CAP and len(recent) > KEEP_MIN: recent.pop(0)
            text = ctx_text(summary, recent)
        n = tok(text); maxc = max(maxc, n)
        if i in (1, 5, 10, 20, 30, 40): rows.append((i, n))
    return text, maxc, rows, calls, summary
def fmt(name, rows, maxc, calls, p):
    r = dict(rows)
    return f"{name}: turn 10 {r[10]} | turn 20 {r[20]} | turn 40 {r[40]} | max {maxc} | calls {calls} | facts {sum(p.values())} of 3"
def main():
    out = open(sys.argv[1], "w", encoding="utf8")
    def log(s=""): out.write(s + "\n"); print(s)
    log(f"python {platform.python_version()} | tiktoken {version('tiktoken')} cl100k_base")
    log(f"cap {CAP} | summary cap {SUMCAP} | 40 turns | facts at turns 2, 5, 9")
    log("[R] rules, no model")
    for pol, sm in (("full", None), ("trim", None), ("summary", rule_sum)):
        text, maxc, rows, calls, summary = run(pol, sm, log)
        p = present(text)
        log(fmt(pol, rows, maxc, calls, p))
    text, maxc, rows, calls, summary = run("summary", rule_pin, log)
    p = present(text)
    log(fmt("pin", rows, maxc, calls, p))
    log("[L] SmolLM2-135M-Instruct-Q8_0, temperature 0")
    from llama_cpp import Llama
    llm = Llama(model_path="models/SmolLM2-135M-Instruct-Q8_0.gguf", n_ctx=2048, seed=0, verbose=False)
    def llm_sum(old, folded):
        conv = "\n".join(f"{r}: {t}" for r, t in folded)
        prompt = ("Update the running summary of a support chat. Keep every order number, city and delivery time.\n"
                  f"Old summary: {old or '(empty)'}\nNew messages:\n{conv}\nNew summary:")
        r = llm.create_chat_completion(messages=[{"role": "user", "content": prompt}], temperature=0, max_tokens=SUMCAP)
        s = r["choices"][0]["message"]["content"].strip()
        ids = ENC.encode(s)
        return ENC.decode(ids[:SUMCAP]) if len(ids) > SUMCAP else s
    text, maxc, rows, calls, summary = run("summary", llm_sum, log)
    p = present(text)
    log(fmt("model", rows, maxc, calls, p))
    log("summary starts: " + summary.replace("\n", " ")[:70])
main()
