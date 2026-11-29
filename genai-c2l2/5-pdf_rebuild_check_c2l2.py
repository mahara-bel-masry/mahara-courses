# Build the lab corpus twice from the same source text and compare file hashes.
import hashlib, os
import ingest_pipeline_c2l2 as m

res = []
for i in (1, 2):
    m.ROOT = "/tmp/cb%d" % i
    m.CORPUS = m.ROOT + "/corpus"
    m.make_corpus()
    res.append({f: hashlib.sha256(open(m.CORPUS + "/" + f, "rb").read()).hexdigest()[:12] for f in sorted(os.listdir(m.CORPUS))})
for f in res[0]:
    print("%s | build1 %s | build2 %s | %s" % (f, res[0][f], res[1][f], "SAME" if res[0][f] == res[1][f] else "DIFFERENT"))
