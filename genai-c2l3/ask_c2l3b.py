# L9 lab: same 8 golden questions as L8 (foundation reuse, declared) against each chunking method
# metrics per method: file recall@1/@3, line recall@1/@3 (gold line inside returned chunk),
# same-text slots wasted in top-3, chunk count, sentence-cuts; printed with a result sha
import json, os, sys, hashlib
import faiss
from sentence_transformers import SentenceTransformer
from chunk_c2l3b import METHODS, load_docs

QUESTIONS = [("أجهز إيه علشان أسافر بره", "visa.pdf", 2), ("لو غيرت رأيي قبل الرحلة بأسبوع هاخد فلوسي", "cancel.html", 1),
 ("أحط الشامبو في الشنطة اللي معايا", "bags.pdf", 3), ("هدخل الأوضة إمتى", "hotel.html", 1),
 ("لو تعبت في السفر مين يدفع", "insure.pdf", 2), ("أكلمكم الساعة تمانية بالليل", "contact.html", 1),
 ("الشنطة التقيلة أقصى وزن كام", "bags.pdf", 1), ("الفطار محسوب في السعر", "hotel.html", 3)]

def build(model, ch):
    E = model.encode([c[2] for c in ch], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
    idx = faiss.IndexFlatIP(E.shape[1]); idx.add(E); return idx, E

def gold_line(docs, gf, gl):
    # gold file may have been deduped away (visa.pdf vs visa-copy.pdf share text):
    # match by exact file name first, then by identical text (L8 matched by text hash)
    t = next((d["text"] for d in docs if d["file"] == gf), None)
    if t is None:
        import ingest_c2l2b
        gt = ingest_c2l2b.extract(os.path.join(ingest_c2l2b.CORPUS, gf))
        t = next(d["text"] for d in docs if d["text"] == gt)
    return [x for x in t.split("\n") if x.strip()][gl]

def run(model, docs, label, ch, cuts):
    idx, _ = build(model, ch)
    Q = model.encode([q for q, _, _ in QUESTIONS], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
    S, I = idx.search(Q, len(ch)); f1 = f3 = l1 = l3 = waste = 0; lines = []
    for (q, gf, gl), s, ii in zip(QUESTIONS, S, I):
        gline = gold_line(docs, gf, gl)
        gfile = next(d["file"] for d in docs if gline in d["text"])
        hits = [j for j in ii if ch[j][0] == gfile]
        fhit1 = len(hits) > 0 and hits[0] == ii[0]
        fhit3 = len(hits) > 0 and ii.tolist().index(hits[0]) < 3
        lrank = next((r + 1 for r, j in enumerate(ii) if ch[j][0] == gfile and gline in ch[j][2]), 0)
        lhit1 = lrank == 1; lhit3 = 0 < lrank <= 3
        w = 3 - len(set(ch[j][2] for j in ii[:3])); waste += w
        f1 += fhit1; f3 += fhit3; l1 += lhit1; l3 += lhit3
        lines.append("Q: %s | top1 %s c%d (%.3f) | file %s | gold line rank %d | waste %d" % (
            q, ch[ii[0]][0], ch[ii[0]][1], s[0], "HIT@1" if fhit1 else ("HIT@3" if fhit3 else "MISS"), lrank, w))
    lines.append("%s: chunks %d cuts(mid-word/mid-sentence) %d | file recall@1 %d/%d recall@3 %d/%d | line recall@1 %d/%d recall@3 %d/%d | same-text slots in top-3: %d" % (
        label, len(ch), cuts, f1, len(QUESTIONS), f3, len(QUESTIONS), l1, len(QUESTIONS), l3, len(QUESTIONS), waste))
    return lines

if __name__ == "__main__":
    print("metric rules: file hit = the gold file's doc (matched by identical text, dedup keeps visa-copy/cancel-old-site) appears in results; line hit = a returned chunk CONTAINS the full gold line text (declared rule for chunks that span or merge lines); rank = position in the full result list; rank 0 = the gold line never appears in the results. waste = repeated chunk texts inside top-3.")
    docs = load_docs()
    m = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", device="cpu")
    out = []
    for name, fn in METHODS.items():
        ch, cuts = fn(docs)
        out += run(m, docs, name, ch, cuts)
        out.append("")
    text = "\n".join(out)
    print(text)
    print("result sha256 %s" % hashlib.sha256(text.encode()).hexdigest())
