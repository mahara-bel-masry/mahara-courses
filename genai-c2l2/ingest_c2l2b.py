# deterministic ingestion: files in, docs.jsonl out, one decision line per file
import hashlib, json, os, re, sys, unicodedata
import pymupdf
from lxml import html as LH
ROOT = os.path.dirname(os.path.abspath(__file__)); CORPUS = os.path.join(ROOT, "corpus")
def norm(t):
    t = unicodedata.normalize("NFC", t)
    t = re.sub(r"[ \t\u00a0]+", " ", t)
    return re.sub(r"\s*\n\s*", "\n", t).strip()
def extract(path):
    if path.endswith(".pdf"):
        t = "\n".join(p.get_text(sort=True) for p in pymupdf.open(path))
    else:
        tree = LH.fromstring(open(path, "rb").read())
        for bad in tree.xpath("//script|//style|//nav|//footer"): bad.getparent().remove(bad)
        t = "\n".join(x.strip() for x in tree.itertext() if x.strip())
    return norm(t)
def ingest(names):
    log, docs, seen_b, seen_t = [], [], {}, {}
    for f in names:
        raw = open(os.path.join(CORPUS, f), "rb").read(); bh = hashlib.sha256(raw).hexdigest()
        if bh in seen_b: log.append("%s | SKIP same bytes as %s | %s" % (f, seen_b[bh], bh[:12])); continue
        seen_b[bh] = f; t = extract(os.path.join(CORPUS, f))
        if len(t) < 20: log.append("%s | FLAG no text, needs OCR | %s" % (f, bh[:12])); continue
        th = hashlib.sha256(t.encode("utf-8")).hexdigest()
        if th in seen_t: log.append("%s | SKIP same text as %s | %s" % (f, seen_t[th], th[:12])); continue
        seen_t[th] = f; log.append("%s | INGEST %d chars | %s" % (f, len(t), th[:12])); docs.append({"file": f, "sha256": th, "text": t})
    return log, docs
def dump(docs): return "".join(json.dumps(d, ensure_ascii=False, sort_keys=True) + "\n" for d in docs)
if __name__ == "__main__":
    names = sorted(os.listdir(CORPUS)); log, docs = ingest(names)
    print("\n".join(log)); out = dump(docs)
    open(os.path.join(ROOT, "docs.jsonl"), "w", encoding="utf-8").write(out)
    print("files %d, ingested %d" % (len(names), len(docs)))
    print("docs.jsonl sha256 %s" % hashlib.sha256(out.encode()).hexdigest())
    rlog, rdocs = ingest(list(reversed(names)))
    rout = dump(sorted(rdocs, key=lambda d: d["file"]))
    print("reversed file order, same docs by name: %s" % (rout == out))
    print("reversed order, which copy kept: %s" % sorted(d["file"] for d in rdocs if d["sha256"] in {x["sha256"] for x in docs} and d["file"] not in {x["file"] for x in docs}))
