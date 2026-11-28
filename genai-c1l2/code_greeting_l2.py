"""Lesson 2 support measurement for two narration claims:
1) the Arabic greeting inside the code sample carries the token increase
2) long English words split too (no fixed word=token rule)
Run: /downloads/genai-lab/venv312/bin/python code_greeting_l2.py
"""
import sys
import tiktoken

CODE = 'import tiktoken\nenc = tiktoken.get_encoding("cl100k_base")\nprint(len(enc.encode("أهلا بكم")))'
CODE_NO_AR = 'import tiktoken\nenc = tiktoken.get_encoding("cl100k_base")\nprint(len(enc.encode("")))'
GREETING = "أهلا بكم"
LONG_EN = "antidisestablishmentarianism"

print("== lesson 2 code greeting measurement ==")
print(f"python: {sys.version.split()[0]} | tiktoken: {tiktoken.__version__} | measured 2026-11-27")
print()
for name in ("cl100k_base", "o200k_base"):
    enc = tiktoken.get_encoding(name)
    full = len(enc.encode(CODE))
    noar = len(enc.encode(CODE_NO_AR))
    greet = len(enc.encode(GREETING))
    pieces = [enc.decode([t]) for t in enc.encode(LONG_EN)]
    print(f"-- {name}")
    print(f"code with greeting: {full} tokens")
    print(f"code without greeting (empty string): {noar} tokens")
    print(f"greeting alone (أهلا بكم): {greet} tokens -> {[enc.decode([t]) for t in enc.encode(GREETING)]}")
    print(f"long EN word '{LONG_EN}': {len(enc.encode(LONG_EN))} tokens -> {pieces}")
    print()
