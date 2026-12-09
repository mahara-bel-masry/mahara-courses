"""Two chunkers, so the lesson can compare them instead of asserting that one is better.

sentence_chunks: packs sentences into chunks of two sentences with one sentence of overlap.
window_chunks: cuts the text every forty words with ten words of overlap, ignoring sentence edges.
"""
import re

SENTENCE = re.compile(r"(?<=[.!?])\s+")


def sentences(text):
    return [s.strip() for s in SENTENCE.split(" ".join(text.split())) if s.strip()]


def sentence_chunks(text, size=2, overlap=1):
    sents = sentences(text)
    chunks, i = [], 0
    while i < len(sents):
        part = sents[i:i + size]
        chunks.append(" ".join(part))
        if i + size >= len(sents):
            break
        i += size - overlap
    return chunks


def window_chunks(text, size=40, overlap=10):
    words = " ".join(text.split()).split(" ")
    chunks, i = [], 0
    while i < len(words):
        chunks.append(" ".join(words[i:i + size]))
        if i + size >= len(words):
            break
        i += size - overlap
    return chunks
