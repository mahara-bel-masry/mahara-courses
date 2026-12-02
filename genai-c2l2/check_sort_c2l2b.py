# is the word reversal caused by sort=True? extract visa.pdf with sort on and off and compare
import os, pymupdf
from ingest_c2l2b import CORPUS, norm
p = os.path.join(CORPUS, "visa.pdf")
t_on = norm("\n".join(pg.get_text(sort=True) for pg in pymupdf.open(p)))
t_off = norm("\n".join(pg.get_text(sort=False) for pg in pymupdf.open(p)))
print("sort=True first line: %s" % t_on.split("\n")[0])
print("sort=False first line: %s" % t_off.split("\n")[0])
print("identical text: %s" % (t_on == t_off))
