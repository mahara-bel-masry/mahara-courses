# questions -> top 3 chunks -> recall at FILE level and at LINE level, with and without dedup
import json, os, sys, hashlib
import faiss
from sentence_transformers import SentenceTransformer
from ingest_c2l2b import extract, CORPUS
from index_c2l2b import chunks, build
# gold per question: (file, line index) - the exact line that answers the question
QUESTIONS = [("أجهز إيه علشان أسافر بره", "visa.pdf", 2), ("لو غيرت رأيي قبل الرحلة بأسبوع هاخد فلوسي", "cancel.html", 1),
 ("أحط الشامبو في الشنطة اللي معايا", "bags.pdf", 3), ("هدخل الأوضة إمتى", "hotel.html", 1),
 ("لو تعبت في السفر مين يدفع", "insure.pdf", 2), ("أكلمكم الساعة تمانية بالليل", "contact.html", 1),
 ("الشنطة التقيلة أقصى وزن كام", "bags.pdf", 1), ("الفطار محسوب في السعر", "hotel.html", 3)]
def text_of(f): return hashlib.sha256(extract(os.path.join(CORPUS, f)).encode()).hexdigest()
def run(model, docs, label):
    ch = chunks(docs); idx, _ = build(model, ch)
    fh = [text_of(c[0]) for c in ch]
    Q = model.encode([q for q, _, _ in QUESTIONS], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
    S, I = idx.search(Q, len(ch)); f1 = f3 = l1 = l3 = waste = 0; lines = []
    for (q, gf, gl), s, ii in zip(QUESTIONS, S, I):
        gh = text_of(gf)
        h3 = [fh[j] == gh for j in ii[:3]]; fhit1 = h3[0]; fhit3 = any(h3)
        rank = next((r + 1 for r, j in enumerate(ii) if fh[j] == gh and ch[j][1] == gl), 0)
        lhit1 = rank == 1; lhit3 = 0 < rank <= 3
        w = 3 - len(set(ch[j][2] for j in ii[:3])); waste += w
        f1 += fhit1; f3 += fhit3; l1 += lhit1; l3 += lhit3
        lines.append("Q: %s | top1 %s line %d (%.3f) | file %s | gold line %d rank %d | waste %d" % (
            q, ch[ii[0]][0], ch[ii[0]][1], s[0], "HIT@1" if fhit1 else ("HIT@3" if fhit3 else "MISS"), gl, rank, w))
    lines.append("%s: chunks %d file recall@1 %d/%d recall@3 %d/%d | line recall@1 %d/%d recall@3 %d/%d | same-text slots in top-3: %d" % (
        label, len(ch), f1, len(QUESTIONS), f3, len(QUESTIONS), l1, len(QUESTIONS), l3, len(QUESTIONS), waste))
    return lines
if __name__ == "__main__":
    from ingest_c2l2b import ingest
    names = sorted(os.listdir(CORPUS)); _, docs = ingest(names)
    nod = [{"file": f, "text": extract(os.path.join(CORPUS, f))} for f in names]; nod = [d for d in nod if len(d["text"]) >= 20]
    m = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", device="cpu")
    a = run(m, docs, "with dedup"); b = run(m, nod, "without dedup")
    print("\n".join(a + b)); print("result sha256 %s" % hashlib.sha256("\n".join(a + b).encode()).hexdigest())
