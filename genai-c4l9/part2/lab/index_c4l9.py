"""The index. rank_bm25 does the scoring; the tokenizer here decides what a term is, and that choice
matters more than the scoring formula for a corpus this small."""
import re
from rank_bm25 import BM25Okapi

STOP = {"the", "a", "an", "is", "are", "do", "does", "i", "my", "to", "of", "in", "on", "for", "and",
        "it", "at", "when", "how", "what", "can", "with", "be", "you", "your", "we", "our"}


def tokenize(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [w for w in words if w not in STOP]


class Index:
    def __init__(self, items):
        """items: list of (doc_id, chunk_text)."""
        self.items = items
        self.tokens = [tokenize(t) for _, t in items]
        self.bm25 = BM25Okapi(self.tokens)

    def search(self, query, k=3):
        scores = self.bm25.get_scores(tokenize(query))
        order = sorted(range(len(self.items)), key=lambda i: scores[i], reverse=True)
        return [(self.items[i][0], float(scores[i])) for i in order[:k]]
