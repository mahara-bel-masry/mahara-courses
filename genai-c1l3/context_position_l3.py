#!/usr/bin/env python3
"""C1 L3 lab, part 2: does the POSITION of the needed fact change the answer?

Minimal key-value retrieval test (the same shape as the lost-in-the-middle
key-value task): N pairs of key=value lines, one question about one key, and
the target key placed first / in the middle / last.

Model: SmolLM2-135M-Instruct (Q8_0) on llama.cpp, greedy decoding.
This is a [L] labelled stand-in: a 135M model's behaviour says nothing about a
capable hosted model. The hosted case is [W] written-not-run.

Run:  venv312/bin/python smoke/context_position_l3.py | tee logs/smoke-context-position-l3.log
"""
import json
import re
import sys

import llama_cpp
import tiktoken
from llama_cpp import Llama

MODEL = "models/SmolLM2-135M-Instruct-Q8_0.gguf"
PAIR_COUNTS = (5, 10, 20)
TARGET_VALUE = "cairo-7391"
N_CTX = 2048


def make_pairs(n):
    """n pairs; the target key sits at index n//2 in natural order."""
    ti = n // 2
    pairs = []
    for i in range(n):
        key = f"k{i:02d}"
        value = TARGET_VALUE if i == ti else f"v{i:02d}-{1000 + i * 7}"
        pairs.append((key, value))
    return pairs, f"k{ti:02d}"


def build_context(pairs, target_key, position):
    """position: 'first', 'middle', 'last'."""
    rest = [p for p in pairs if p[0] != target_key]
    target = [p for p in pairs if p[0] == target_key][0]
    if position == "first":
        ordered = [target] + rest
    elif position == "middle":
        half = len(rest) // 2
        ordered = rest[:half] + [target] + rest[half:]
    elif position == "last":
        ordered = rest + [target]
    else:
        raise ValueError(position)
    return "\n".join(f"{k}={v}" for k, v in ordered)


def ask(llm, context, enc, label, target_key):
    if context is None:
        user = f"What is the value of {target_key}? Answer with the value only."
    else:
        user = (
            "You are given key=value pairs. Answer the question using them.\n\n"
            f"{context}\n\n"
            f"Question: what is the value of {target_key}? "
            "Answer with the value only."
        )
    messages = [{"role": "user", "content": user}]
    out = llm.create_chat_completion(messages=messages, temperature=0.0, max_tokens=16)
    answer = out["choices"][0]["message"]["content"].strip()
    prompt_tokens_model = out["usage"]["prompt_tokens"]
    prompt_tokens_tt = len(enc.encode(user))
    found = TARGET_VALUE in answer.lower()
    clean = re.sub(r"\s+", " ", answer)[:60]
    print(f"{label:<22} tiktoken={prompt_tokens_tt:>5} model={prompt_tokens_model:>5} "
          f"correct={'YES' if found else 'no '} answer={clean!r}")
    return found


def main():
    print("llama_cpp model:", MODEL, "| llama_cpp", llama_cpp.__version__, "| greedy, max_tokens=16")
    print("tiktoken", tiktoken.__version__, "| python", sys.version.split()[0])
    print(f"task: key=value pairs, ask value of one key (true value {TARGET_VALUE})")
    print()
    enc = tiktoken.get_encoding("o200k_base")
    llm = Llama(model_path=MODEL, n_ctx=N_CTX, verbose=False, seed=0)
    results = {}
    pairs5, key5 = make_pairs(5)
    results["no context"] = ask(llm, None, enc, "control: no context", key5)
    for n in PAIR_COUNTS:
        pairs, target_key = make_pairs(n)
        for position in ("first", "middle", "last"):
            ctx = build_context(pairs, target_key, position)
            label = f"n={n:<2} {target_key} {position}"
            results[f"n{n}-{position}"] = ask(llm, ctx, enc, label, target_key)
        print()
    print("summary:", json.dumps({k: bool(v) for k, v in results.items()}))
    print("NOTE: 135M model = [L] stand-in. A capable hosted model needs its own run [W].")


if __name__ == "__main__":
    main()
