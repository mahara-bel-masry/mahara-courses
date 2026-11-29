# C2 L2: print the 9 file sizes and the extracted text of the 6 ingested documents.
import os
import ingest_pipeline_c2l2 as m

print("== file sizes in bytes ==")
for f in sorted(os.listdir(m.CORPUS)):
    print("%s | %d" % (f, os.path.getsize(os.path.join(m.CORPUS, f))))
manifest, docs = m.ingest()
print("== extracted text of the %d ingested documents ==" % len(docs))
for f, t in docs:
    print("--- %s ---" % f)
    print(t)
