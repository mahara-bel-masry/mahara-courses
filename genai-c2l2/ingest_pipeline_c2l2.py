# C2 L2 lab: messy files -> deterministic ingestion -> chunk -> embed -> faiss -> recall@k
import hashlib, json, os, re, subprocess, sys, unicodedata, shutil
import pymupdf as fitz, faiss, numpy as np
from lxml import html as LH
from sentence_transformers import SentenceTransformer

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ingest_c2l2")
CORPUS = os.path.join(ROOT, "corpus")
CHROME = "/usr/bin/google-chrome"

DOCS = {
 "returns": ("سياسة الإرجاع", ["تقدر ترجع المنتج خلال 14 يوم من تاريخ الاستلام لو لسه في علبته.", "المنتجات المفتوحة بتتقبل بس لو فيها عيب مصنعي.", "الفلوس بترجع على نفس وسيلة الدفع خلال 7 أيام عمل بعد ما المخزن يستلم المنتج."]),
 "shipping": ("سياسة الشحن", ["الشحن مجاني للطلبات اللي فوق 500 جنيه.", "الطلب بيوصل خلال 3 لـ 5 أيام عمل داخل القاهرة والجيزة.", "المحافظات التانية ممكن تاخد لحد 7 أيام عمل."]),
 "warranty": ("سياسة الضمان", ["الأجهزة الإلكترونية عليها ضمان سنتين من تاريخ الشراء.", "الضمان مبيغطيش الكسر أو السوائل.", "لازم تقدم الفاتورة الأصلية عشان تستفيد من الضمان."]),
 "payment": ("طرق الدفع", ["بنقبل الكاش عند الاستلام والكروت البنكية.", "الدفع بالتقسيط متاح على 6 أو 12 شهر للطلبات فوق 2000 جنيه.", "كل عمليات الدفع بالكارت بتتأكد برسالة على موبايلك."]),
 "privacy": ("سياسة الخصوصية", ["بنحتفظ ببيانات الطلب 24 شهر بعد آخر عملية شراء.", "تقدر تطلب مسح بياناتك في أي وقت من صفحة حسابك.", "مبنبيعش بياناتك لأي جهة تانية."]),
 "support": ("خدمة العملاء", ["خدمة العملاء شغالة من 9 الصبح لـ 9 بالليل كل يوم عدا الجمعة.", "تقدر تبعت شكوى من التطبيق وبنرد خلال 48 ساعة.", "الرقم الموحد 16000 والمكالمة بتتحسب بسعر المكالمة المحلية."]),
}
# (question, gold doc id) - written with few shared words on purpose
QUESTIONS = [
 ("عايز أبدّل الحاجة اللي اشتريتها", "returns"),
 ("هستلم أوردري إمتى لو ساكن في إسكندرية", "shipping"),
 ("الموبايل باظ بعد سنة هيتصلح ببلاش", "warranty"),
 ("ينفع أدفع على أقساط", "payment"),
 ("إزاي أخلي الشركة تنسى بياناتي", "privacy"),
 ("لو عندي مشكلة أكلم مين الساعة 10 بالليل", "support"),
 ("الكارت اتخصم والفلوس رجعتلي إمتى", "returns"),
 ("الشحن ببلاش لو الطلب كام", "shipping"),
]

CSS = "body{font-family:'Noto Kufi Arabic';font-size:16px;direction:rtl}"

def make_corpus():
    shutil.rmtree(ROOT, ignore_errors=True); os.makedirs(CORPUS)
    def page(did, noisy):
        title, paras = DOCS[did]
        body = "".join("<p>%s</p>" % p for p in paras)
        if noisy:
            return ('<html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>%s</style><script>var track=1;</script></head><body>'
                    '<nav>الرئيسية | المنتجات | اتصل بينا</nav><h1>%s</h1>\n\n   %s\n<footer>جميع الحقوق محفوظة 2026</footer>'
                    '<script>console.log("x")</script></body></html>') % (CSS, title, body)
        return '<html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>%s</style></head><body><h1>%s</h1>%s</body></html>' % (CSS, title, body)
    def to_pdf(did, name):
        h = os.path.join(ROOT, name + ".tmp.html"); open(h, "w", encoding="utf-8").write(page(did, False))
        subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        "--print-to-pdf=" + os.path.join(CORPUS, name + ".pdf"), "file://" + h],
                       check=True, capture_output=True); os.remove(h)
    for did in ("returns", "warranty", "privacy"): to_pdf(did, did)
    for did in ("shipping", "payment", "support"):
        open(os.path.join(CORPUS, did + ".html"), "w", encoding="utf-8").write(page(did, True))
    # exact byte copy, and same text in different markup (only text hash catches it)
    shutil.copyfile(os.path.join(CORPUS, "returns.pdf"), os.path.join(CORPUS, "returns-copy.pdf"))
    open(os.path.join(CORPUS, "shipping-old-site.html"), "w", encoding="utf-8").write(
        page("shipping", False).replace("<p>", "<div>").replace("</p>", "</div>"))
    # scanned PDF: image only, no text layer
    src = fitz.open(os.path.join(CORPUS, "payment.pdf")) if os.path.exists(os.path.join(CORPUS, "payment.pdf")) else None
    h = os.path.join(ROOT, "scan.tmp.html"); open(h, "w", encoding="utf-8").write(page("payment", False))
    tmp = os.path.join(ROOT, "scan.tmp.pdf")
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf=" + tmp, "file://" + h], check=True, capture_output=True)
    pix = fitz.open(tmp)[0].get_pixmap(dpi=100); out = fitz.open(); pg = out.new_page(width=pix.width, height=pix.height)
    pg.insert_image(pg.rect, pixmap=pix); out.save(os.path.join(CORPUS, "scan-payment.pdf"))
    os.remove(h); os.remove(tmp)

def norm(t):
    t = unicodedata.normalize("NFC", t)
    t = re.sub(r"[ \t\u00a0]+", " ", t)
    t = re.sub(r"\s*\n\s*", "\n", t).strip()
    return t

def extract(path):
    if path.endswith(".pdf"):
        d = fitz.open(path); t = "\n".join(p.get_text() for p in d)
    else:
        tree = LH.fromstring(open(path, "rb").read())
        for bad in tree.xpath("//script|//style|//nav|//footer"): bad.getparent().remove(bad)
        t = "\n".join(x.strip() for x in tree.itertext() if x.strip())
    return norm(t)

def ingest():
    manifest, seen_bytes, seen_text, docs = [], {}, {}, []
    for f in sorted(os.listdir(CORPUS)):
        p = os.path.join(CORPUS, f); raw = open(p, "rb").read()
        bh = hashlib.sha256(raw).hexdigest()[:12]
        if bh in seen_bytes:
            manifest.append((f, "SKIP duplicate bytes of " + seen_bytes[bh], bh, 0)); continue
        seen_bytes[bh] = f
        t = extract(p)
        if len(t) < 20:
            manifest.append((f, "FLAGGED no text layer (needs OCR), not indexed", bh, len(t))); continue
        th = hashlib.sha256(t.encode("utf-8")).hexdigest()[:12]
        if th in seen_text:
            manifest.append((f, "SKIP duplicate text of " + seen_text[th], th, len(t))); continue
        seen_text[th] = f
        manifest.append((f, "INGEST", th, len(t))); docs.append((f, t))
    return manifest, docs

def chunk(docs):
    out = []
    for f, t in docs:
        for i, line in enumerate(l for l in t.split("\n") if l.strip()):
            out.append((f, i, line))
    return out

def run_index(model, chunks, gold_hash, texth, label):
    E = model.encode([c[2] for c in chunks], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
    idx = faiss.IndexFlatIP(E.shape[1]); idx.add(E)
    Q = model.encode([q for q, _ in QUESTIONS], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
    S, I = idx.search(Q, 3)
    r1 = r3 = dup_slots = 0
    print("-- %s: %d chunks --" % (label, len(chunks)))
    for (q, g), s, ii in zip(QUESTIONS, S, I):
        hs = [texth[chunks[j][0]] for j in ii]
        h1 = hs[0] == gold_hash[g]; h3 = gold_hash[g] in hs
        # a slot is wasted when two of the top-3 chunks are the very same chunk text from a duplicate file
        texts = [chunks[j][2] for j in ii]; dup_slots += len(texts) - len(set(texts))
        r1 += h1; r3 += h3
        print("Q: %s | top1 %s line %d (%.3f) | %s" % (q, chunks[ii[0]][0], chunks[ii[0]][1], s[0], "HIT@1" if h1 else ("HIT@3" if h3 else "MISS")))
    print("%s: recall@1 %d/%d  recall@3 %d/%d  wasted top-3 slots (same text twice): %d" % (label, r1, len(QUESTIONS), r3, len(QUESTIONS), dup_slots))

def main():
    if "--build" in sys.argv:
        make_corpus(); print("corpus built in", CORPUS); return
    manifest, docs = ingest()
    print("== manifest (file | decision | hash12 | chars) ==")
    for m in manifest: print("%s | %s | %s | %d" % m)
    texth = {}
    for f in sorted(os.listdir(CORPUS)):
        t = extract(os.path.join(CORPUS, f))
        texth[f] = hashlib.sha256(t.encode("utf-8")).hexdigest()[:12]
    gold_file = {"returns": "returns.pdf", "shipping": "shipping.html", "warranty": "warranty.pdf",
                 "payment": "payment.html", "privacy": "privacy.pdf", "support": "support.html"}
    gold_hash = {k: texth[v] for k, v in gold_file.items()}
    print("== %d docs, %d chunks after dedup ==" % (len(docs), len(chunk(docs))))
    model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", device="cpu")
    run_index(model, chunk(docs), gold_hash, texth, "with dedup")
    nodedup = [(f, extract(os.path.join(CORPUS, f))) for f in sorted(os.listdir(CORPUS))]
    nodedup = [(f, t) for f, t in nodedup if len(t) >= 20]
    run_index(model, chunk(nodedup), gold_hash, texth, "without dedup")
    print("versions: python %s faiss %s pymupdf %s" % (sys.version.split()[0], faiss.__version__, fitz.__version__))

if __name__ == "__main__":
    main()
