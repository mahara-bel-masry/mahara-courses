# L9 lab: parameterized chunking over the same docs as L8 (foundation reuse, declared)
# methods: fixed chars, fixed chars + overlap, by-sentence groups
# each chunk: (file, chunk_id, text); stats: count + sentence boundaries cut
import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))

def load_docs():
    return [json.loads(l) for l in open(os.path.join(ROOT, "docs.jsonl"), encoding="utf-8")]

SENT_END = re.compile(r"[.!؟?…]\s*$")

def cut_boundary(text, end):
    # a boundary at position end (exclusive) cuts a sentence if what precedes it
    # does not end a sentence and what follows continues non-whitespace text
    before = text[:end].rstrip()
    after = text[end:].lstrip()
    if not before or not after:
        return False
    if after[0] == "\n" or before.endswith("\n"):
        return False
    return not SENT_END.search(before)

def fixed_chars(docs, n):
    out, cuts = [], 0
    for d in docs:
        t = d["text"]; cid = 0
        for s in range(0, len(t), n):
            e = min(s + n, len(t))
            piece = t[s:e].strip()
            if piece:
                out.append((d["file"], cid, piece)); cid += 1
            if e < len(t) and cut_boundary(t, e):
                cuts += 1
    return out, cuts

def fixed_overlap(docs, n, ov):
    out, cuts = [], 0
    step = n - ov
    for d in docs:
        t = d["text"]; cid = 0
        for s in range(0, len(t), step):
            e = min(s + n, len(t))
            piece = t[s:e].strip()
            if piece:
                out.append((d["file"], cid, piece)); cid += 1
            if e < len(t) and cut_boundary(t, e):
                cuts += 1
            if e >= len(t):
                break
    return out, cuts

def by_sentence(docs, max_chars):
    out, cuts = [], 0
    for d in docs:
        # sentences = split on sentence-ending punctuation, keep line structure
        sents = []
        for line in d["text"].split("\n"):
            line = line.strip()
            if not line:
                continue
            parts = re.split(r"(?<=[.!؟?…])\s+", line)
            sents.extend(p for p in parts if p)
        buf, cid = "", 0
        for s in sents:
            if buf and len(buf) + 1 + len(s) > max_chars:
                out.append((d["file"], cid, buf)); cid += 1; buf = s
            else:
                buf = s if not buf else buf + " " + s
        if buf:
            out.append((d["file"], cid, buf)); cid += 1
    return out, cuts  # cuts = 0 by construction

# sizes tuned to this corpus (docs are 123-152 chars, lines 5-53 chars):
# fixed-120 = the old lesson's method; by-sentence-120 = same granularity, no cuts;
# fixed-240 = whole doc per chunk (docs < 240 chars) = "no chunking" reference, added at the strict reviewer's measurement
METHODS = {
    "fixed-60": lambda d: fixed_chars(d, 60),
    "fixed-120": lambda d: fixed_chars(d, 120),
    "fixed-120-ov30": lambda d: fixed_overlap(d, 120, 30),
    "by-sentence-120": lambda d: by_sentence(d, 120),
    "fixed-240": lambda d: fixed_chars(d, 240),
}

if __name__ == "__main__":
    import hashlib
    from sentence_transformers import SentenceTransformer
    docs = load_docs()
    tok = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", device="cpu").tokenizer
    print("cut rule: the metric counts mid-word/mid-sentence cuts: a chunk boundary inside a doc counts when the text before it does not end with sentence punctuation [.!؟?…] and the text after it continues on the same line; boundaries at line starts/ends never count. Each counted cut below is classified mid-word (no whitespace at the boundary) or word-boundary (whitespace on either side).")
    print("doc token counts (tokenizer incl. special tokens): " + ", ".join("%s %d" % (d["file"], len(tok.encode(d["text"]))) for d in docs) + " | max doc = %d tokens" % max(len(tok.encode(d["text"])) for d in docs))
    print("sentence rule: sentences are found by splitting each line on sentence-ending punctuation [.!؟?…] followed by whitespace; in THIS corpus every line of every doc is a single sentence, so by-sentence = packing whole lines into <=120-char chunks for ALL six docs (not only the three broken PDFs); the comparison tests char-cut boundaries vs line-aligned boundaries, not sentence detection.")
    for name, fn in METHODS.items():
        ch, cuts = fn(docs)
        h = hashlib.sha256("\n".join("%s|%d|%s" % c for c in ch).encode()).hexdigest()
        mx = max(len(tok.encode(c[2])) for c in ch)
        print("%s: docs %d chunks %d cuts(mid-word/mid-sentence) %d max-tokens-per-chunk %d (tokenizer count incl. special tokens) chunklist-sha256 %s" % (name, len(docs), len(ch), cuts, mx, h))
        # log every counted cut with its location and class (for char methods with cuts)
        if name.startswith("fixed") and name != "fixed-240":
            n, ov = (60, 0) if name == "fixed-60" else ((120, 0) if name == "fixed-120" else (120, 30))
            step = n - ov
            mw = wb = 0
            for d in docs:
                t = d["text"]
                for s in range(0, len(t), step):
                    e = min(s + n, len(t))
                    if e < len(t) and cut_boundary(t, e):
                        cls = "word-boundary" if (t[e-1].isspace() or t[e].isspace()) else "mid-word"
                        mw += cls == "mid-word"; wb += cls == "word-boundary"
                        print("  cut in %s at char %d (%s): ...%s | %s..." % (d["file"], e, cls, t[max(0,e-25):e], t[e:e+25]))
                    if e >= len(t):
                        break
            print("  %s cut classes: %d mid-word, %d word-boundary" % (name, mw, wb))
        if name == "fixed-120":
            # tail chunk length per doc (last chunk when the doc has more than one)
            for d in docs:
                t = d["text"]
                if len(t) > 120:
                    print("  tail chunk: %s %d chars" % (d["file"], len(t) - 120))
