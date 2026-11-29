# Two tiny demos for C2 L2: one-character change in sha256, and NFC on an Arabic letter written two ways.
import hashlib, unicodedata

def h(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

a = "الشحن مجاني للطلبات اللي فوق 500 جنيه."
b = "الشحن مجاني للطلبات اللي فوق 501 جنيه."
print("text A:", a)
print("text B:", b)
print("sha256 A:", h(a))
print("sha256 B:", h(b))
print("hex length:", len(h(a)), "bits:", len(h(a)) * 4)
print("same hash:", h(a) == h(b))
print()
one = "\u0623"            # alef with hamza above, one code point
two = "\u0627\u0654"      # alef + combining hamza above, two code points
print("one code point  :", one, len(one), [hex(ord(c)) for c in one])
print("two code points :", two, len(two), [hex(ord(c)) for c in two])
print("equal before NFC:", one == two, "| hash equal:", h(one) == h(two))
print("equal after  NFC:", unicodedata.normalize("NFC", two) == one, "| hash equal:", h(unicodedata.normalize("NFC", two)) == h(one))
print()
sp1 = "تقدر ترجع المنتج خلال 14 يوم."
sp2 = "تقدر   ترجع المنتج\u00a0خلال 14 يوم. "
print("spaces differ, hash equal:", h(sp1) == h(sp2))
import re
def clean(t):
    t = unicodedata.normalize("NFC", t)
    t = re.sub(r"[ \t\u00a0]+", " ", t)
    return re.sub(r"\s*\n\s*", "\n", t).strip()
print("after cleaning, hash equal:", h(clean(sp1)) == h(clean(sp2)))
