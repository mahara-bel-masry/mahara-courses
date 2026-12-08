"""The corpus and the index, same eight invented documents as the previous lesson.

Everything here is made up for the lesson. There is no real customer data, and no model is called.

Kept in its own file so the test set can be run against exactly the corpus the generator was run
against: a check measured on a different corpus than the one it guards is not measuring anything.
"""

import re

from rank_bm25 import BM25Okapi

DOCS = [
    ("D1", "refunds", """You can return an item within fourteen days of delivery. The item must be unused
and in its original packaging. Digital goods are not refundable once downloaded. A refund is issued
within five working days after the returned item is inspected."""),
    ("D2", "delivery", """Orders inside Cairo arrive in one to two days. Orders to Giza arrive in two to
three days. Other governorates take three to five days. Orders placed after four in the afternoon are
processed the next working day."""),
    ("D3", "shipping fees", """Shipping is free on orders above five hundred pounds. Below that the fee is
forty pounds. Remote areas carry an extra twenty five pounds."""),
    ("D4", "payment", """We accept cards, wallets and cash on delivery. Cash on delivery carries a fee of
fifteen pounds. Installment plans are available only on orders above one thousand pounds."""),
    ("D5", "returns process", """Start a return from the order page. Print the label we send you. Drop the
parcel at any branch of our courier. Inspection takes up to three days after the parcel arrives."""),
    ("D6", "account access", """A password reset link is sent by email and stays valid for fifteen minutes.
If it expires, request a new one. Changing the phone number on the account needs a photo of your id."""),
    ("D7", "warranty", """Electronics carry a twelve month warranty. The warranty covers manufacturing
defects. It does not cover water damage or a broken screen."""),
    ("D8", "tracking", """A tracking number is sent by sms when the order leaves the warehouse. If no
tracking number arrives, contact support with the order number. A parcel delayed more than three days
is escalated to the courier."""),
]

QUESTIONS = [
    ("Q1", "How many days do I have to return an item?", "D1"),
    ("Q2", "When will my order arrive in Giza?", "D2"),
    ("Q3", "Do I pay for shipping on a small order?", "D3"),
    ("Q4", "Can I pay cash when the courier arrives?", "D4"),
    ("Q5", "How do I send an item back?", "D5"),
    ("Q6", "My password reset link expired, what do I do?", "D6"),
    ("Q7", "Is water damage covered by the warranty?", "D7"),
    ("Q8", "I did not get a tracking number", "D8"),
    ("Q9", "How much is the cash on delivery fee?", "D4"),
    ("Q10", "How long does the refund take to reach my card?", "D1"),
]

STOP = {"the", "a", "an", "is", "are", "do", "does", "i", "my", "to", "of", "in", "on", "for", "and",
        "it", "at", "when", "how", "what", "can", "with", "be", "you", "your", "we", "our"}

SENT = re.compile(r"(?<=[.!?])\s+")


def sentences(text):
    return [s.strip() for s in SENT.split(" ".join(text.split())) if s.strip()]


def sentence_chunks(text, size=2, overlap=1):
    """The chunker that won the previous lesson: two sentences, one sentence of overlap."""
    sents = sentences(text)
    chunks, i = [], 0
    while i < len(sents):
        chunks.append(" ".join(sents[i:i + size]))
        if i + size >= len(sents):
            break
        i += size - overlap
    return chunks


def tokenize(text):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]


def build_items():
    """Every chunk of every document, as (doc_id, chunk_text)."""
    items = []
    for doc_id, _topic, text in DOCS:
        for c in sentence_chunks(text):
            items.append((doc_id, c))
    return items


def build_index():
    return Index(build_items())


class Index:
    def __init__(self, items):
        self.items = items
        self.tokens = [tokenize(t) for _, t in items]
        self.bm25 = BM25Okapi(self.tokens)

    def search(self, query, k=3):
        scores = self.bm25.get_scores(tokenize(query))
        order = sorted(range(len(self.items)), key=lambda i: scores[i], reverse=True)
        return [(self.items[i][0], self.items[i][1]) for i in order[:k]]
