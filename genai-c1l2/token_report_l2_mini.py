"""Lesson 2 lab: token report for EN / AR / code / JSON on cl100k_base and o200k_base.
Deterministic token counts: same text + same encoding = same numbers every run.
Network: the first use of an encoding downloads its vocab file once, then it is
cached locally (tiktoken cache); counting itself never touches the network.
Run: uv run python token_report_l2.py
Price basis printed in the header is a dated assumption, not a live lookup.
"""
import platform
import re
import sys

import tiktoken

TEXT_EN = "We use tokens to measure how much every prompt costs before we send it"
TEXT_AR = "إحنا بنقيس تكلفة كل برومبت بالتوكنز قبل ما نبعته وده بيوفر فلوس"
TEXT_CODE = 'import tiktoken\nenc = tiktoken.get_encoding("cl100k_base")\nprint(len(enc.encode("أهلا بكم")))'
TEXT_JSON = '{"product": "headphones", "السعر": 450, "الحالة": "في الطريق"}'

PRICE_PER_1M_USD = 0.15  # gpt-4o-mini input, developers.openai.com/api/docs/models/gpt-4o-mini opened 2026-11-27; gpt-4o-mini listed Deprecated; worked example only
PRICE_LABEL = "gpt-4o-mini input"

def words(text):
    return len(re.findall(r"[؀-ۿa-zA-Z0-9]+", text))

def report(label, text, enc, counts):
    tokens = len(enc.encode(text))
    counts[(label, enc.name)] = tokens
    chars = len(text)
    w = words(text)
    cost = tokens * PRICE_PER_1M_USD / 1_000_000
    print(f"== text: {label}")
    print(text)
    print(f"encoding: {enc.name}")
    print(f"chars: {chars}")
    print(f"words: {w}")
    print(f"tokens: {tokens}")
    print(f"chars_per_token: {chars / tokens:.2f}")
    print(f"words_per_token: {w / tokens:.2f}")
    print(f"cost_usd: {cost:g}")
    print()

def main():
    enc_old = tiktoken.get_encoding("cl100k_base")
    enc_new = tiktoken.get_encoding("o200k_base")
    print("== lesson 2 token report ==")
    print(f"python: {sys.version.split()[0]} | platform: {platform.machine()}")
    print(f"tiktoken: {tiktoken.__version__}")
    print(f"price basis: {PRICE_LABEL} ${PRICE_PER_1M_USD:.2f} per 1M tokens "
          "(developers.openai.com/api/docs/models/gpt-4o-mini opened 2026-11-27; "
          f"gpt-4o-mini listed Deprecated; price is a worked example of the arithmetic)")
    print(f"vocab: cl100k_base n_vocab={enc_old.n_vocab} | o200k_base n_vocab={enc_new.n_vocab}")
    print(f"model map (tiktoken.encoding_name_for_model): gpt-4o -> "
          f"{tiktoken.encoding_name_for_model('gpt-4o')} | gpt-4 -> "
          f"{tiktoken.encoding_name_for_model('gpt-4')}")
    print()
    counts = {}
    for enc in (enc_old, enc_new):
        for label, text in (("EN", TEXT_EN), ("AR", TEXT_AR),
                            ("CODE", TEXT_CODE), ("JSON", TEXT_JSON)):
            report(label, text, enc, counts)
    per_dollar = 1_000_000 / PRICE_PER_1M_USD
    print("== messages per 1 USD at price basis ==")
    print(f"1 USD buys {per_dollar:,.0f} input tokens at ${PRICE_PER_1M_USD:.2f} per 1M")
    for label, enc_name in (("EN", "cl100k_base"), ("AR", "cl100k_base"), ("AR", "o200k_base")):
        print(f"{label} on {enc_name} ({counts[(label, enc_name)]} tokens): "
              f"{per_dollar / counts[(label, enc_name)]:,.0f} messages per 1 USD")

if __name__ == "__main__":
    main()
