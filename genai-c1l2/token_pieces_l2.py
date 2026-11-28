"""Lesson 2 evidence: actual token pieces of the EN and AR sentences on both encodings.
Deterministic: no randomness. Run: uv run python token_pieces_l2.py
"""
import sys

import tiktoken

TEXT_EN = "We use tokens to measure how much every prompt costs before we send it"
TEXT_AR = "إحنا بنقيس تكلفة كل برومبت بالتوكنز قبل ما نبعته وده بيوفر فلوس"

def show(label, text, enc_name):
    enc = tiktoken.get_encoding(enc_name)
    ids = enc.encode(text)
    pieces = [enc.decode([i]) for i in ids]
    print(f"== {label} on {enc_name}: {len(ids)} tokens")
    print(" | ".join(pieces))
    print()

def main():
    print(f"python: {sys.version.split()[0]} | tiktoken: {tiktoken.__version__}")
    print()
    for enc_name in ("cl100k_base", "o200k_base"):
        show("EN", TEXT_EN, enc_name)
        show("AR", TEXT_AR, enc_name)

if __name__ == "__main__":
    main()
