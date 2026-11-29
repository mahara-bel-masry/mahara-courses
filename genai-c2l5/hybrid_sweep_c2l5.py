"""hybrid_sweep.py - Lesson 11 lab: vector vs keyword vs hybrid retrieval.

One file, one experiment, one log. Everything is in this file: the
corpus (30 policy docs + 10 order-code docs, built right below), the
question set with known answers (6 exact-code + 2 semantic), the
keyword scorer, the weight sweep, and the per-query detail printout.

What the experiment shows: the order-code docs are near-identical
paraphrases of each other, so vector similarity cannot separate
ORD-1007 from ORD-1006; the keyword channel carries the exact code
token the vectors wash out. We sweep the fusion weight from 0.0
(vectors only) to 1.0 (keywords only), log recall@1 at each step, and
then trace the queries that still fail at the extreme weights.

Run:  python hybrid_sweep.py
Deterministic: no randomness anywhere; same library versions give the
same numbers digit for digit (your log should match the lesson's log).
"""
import re
import sys
import numpy as np
import torch
import sentence_transformers
from sentence_transformers import SentenceTransformer

DOCS = [
    "سياسة الإرجاع: تقدر ترجع المنتج خلال 14 يوم من الاستلام",
    "الشحن بيوصل خلال 3 لـ 5 أيام عمل لكل المحافظات",
    "الدفع متاح كاش عند الاستلام أو بالبطاقة البنكية",
    "الضمان بيغطي عيوب الصناعة لمدة سنة كاملة",
    "تقدر تغير عنوان التوصيل قبل ما الطلب يخرج من المخزن",
    "لو المنتج وصلك تالف بنسترجعه على حسابنا",
    "مواعيد التسليم بتتأكد برسالة نصية قبل الشحن",
    "الدفع بالتقسيط متاح على 6 شهور بدون فوائد",
    "الضمان مش بيشمل الكسر الناتج عن سوء الاستخدام",
    "لو غيرت رأيك قبل الشحن تقدر تلغي الطلب كامل",
    "استرداد الفلوس بيحصل على نفس وسيلة الدفع خلال 7 أيام",
    "الشحن السريع متاح للقاهرة والجيزة بتوصيل في نفس اليوم",
    "المحفظة الإلكترونية مقبولة كوسيلة دفع رسمية",
    "مراكز الصيانة المعتمدة موجودة في 8 محافظات",
    "تعديل بيانات الحساب بيتم من صفحة الإعدادات",
    "المنتجات المستعملة مالهاش سياسة إرجاع",
    "التوصيل للمحافظات الحدودية بياخد وقت أطول",
    "التحويل البنكي بيتأكد خلال يوم عمل واحد",
    "فترة الضمان الإضافي بتتشتري منفصلة عند الطلب",
    "العنوان المكتوب غلط بيعطل الشحنة لحد ما تتصحح",
    "الاستبدال بمقاس مختلف متاح مرة واحدة مجانًا",
    "الشحن المجاني للطلبات فوق 500 جنيه",
    "الدفع عند الاستلام مش متاح للطلبات فوق 10000 جنيه",
    "الضمان الدولي ساري في 12 دولة",
    "الطلبات الخاصة زي التغليف الهدايا بتتطلب يوم إضافي",
    "بوليصة الشحن فيها رقم تتبع بيتبعت على الإيميل",
    "بطاقات الهدايا بتتباع بفئات من 100 لـ 5000 جنيه",
    "الأجهزة الكهربائية ليها ضمان سنتين من الوكيل",
    "تغيير رقم التليفون في الطلب ممكن قبل الشحن بس",
    "المنتجات الغذائية مستثناة من الاستبدال",
]
for i in range(10):
    code = f"ORD-{1000 + i}"
    DOCS.append(f"الطلب {code} اتسجل يوم {i + 1} في الشهر وحالته قيد التجهيز في المخزن")

# 6 exact-code queries (gold = doc index) + 2 semantic queries.
CODE_QUERIES = [
    ("فين طلب ORD-1007؟", 37),
    ("ORD-1003", 33),
    ("عايز أعرف حالة ORD-1005", 35),
    ("طلبي ORD-1009 وصل؟", 39),
    ("ORD-1001", 31),
    ("بتابع شحنة ORD-1004", 34),
]
SEM_QUERIES = [("عايز أرجع المنتج", 0), ("الدفع متاح إزاي؟", 2)]

def kw_score(query, doc):
    terms = [t for t in re.findall(r"[A-Za-z0-9ء-ي-]+", query) if len(t) >= 2]
    if not terms:
        return 0.0
    hits = sum(1 for t in terms if t in doc)
    return hits / len(terms)

def run(queries, w_vec, w_kw, label):
    ok_v = ok_h = 0
    print(f"\n== {label} (weights vec={w_vec} kw={w_kw}) ==")
    for q, gold in queries:
        s = QS[q]
        vec_top = int(np.argmax(s))
        kw = KWS[q]
        hyb = w_vec * s + w_kw * kw
        hyb_top = int(np.argmax(hyb))
        ok_v += vec_top == gold
        ok_h += hyb_top == gold
        line = (f"  {q!r} gold={gold} | vector top={vec_top} "
                f"{'OK' if vec_top == gold else 'MISS'} | hybrid top={hyb_top} "
                f"{'OK' if hyb_top == gold else 'MISS'}")
        print(line)
        print(f"    vec[gold]={s[gold]:.3f} vec[top]={s[vec_top]:.3f} | "
              f"kw[gold]={kw[gold]:.2f} kw[top]={kw[vec_top]:.2f} | "
              f"hyb[gold]={hyb[gold]:.3f} hyb[top]={hyb[vec_top]:.3f}")
        if vec_top != gold:
            verdict = "STRICT WIN" if hyb[gold] > hyb[vec_top] else "TIE/LOSS - not a measured improvement"
            print(f"    hybrid vs old vector top {vec_top}: {verdict}")
    print(f"  recall@1: vector {ok_v}/{len(queries)} | hybrid {ok_h}/{len(queries)}")
    return ok_v, ok_h

MODEL_ID = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

print("== versions ==")
print(f"python {sys.version.split()[0]} | numpy {np.__version__} | "
      f"sentence-transformers {sentence_transformers.__version__} | torch {torch.__version__}")
print(f"model: {MODEL_ID} (384-dim embeddings)")

model = SentenceTransformer(MODEL_ID)
E = model.encode(DOCS, normalize_embeddings=True)

ALL = CODE_QUERIES + SEM_QUERIES
QS = {q: model.encode([q], normalize_embeddings=True)[0] @ E.T for q, _ in ALL}
KWS = {q: np.array([kw_score(q, d) for d in DOCS]) for q, _ in ALL}

print(f"\ncorpus: {len(DOCS)} docs (30 policy + 10 order codes ORD-1000..ORD-1009), all written at the top of this file")
print(f"queries: {len(CODE_QUERIES)} exact-code + {len(SEM_QUERIES)} semantic")
print("explanation: order-code docs are near-identical paraphrases of each")
print("  other, so vector similarity cannot separate ORD-1007 from ORD-1006;")
print("  the keyword channel carries the exact code token the vectors wash out.")

# weight sweep on the exact-code queries
print("\n== weight sweep on exact-code queries ==")
print("w_kw | hybrid recall@1 (of 6) | notes")
for w10 in range(0, 11):
    w_kw = w10 / 10.0
    w_vec = 1.0 - w_kw
    ok = 0
    for q, gold in CODE_QUERIES:
        hyb = w_vec * QS[q] + w_kw * KWS[q]
        ok += int(np.argmax(hyb)) == gold
    print(f"  {w_kw:.1f} | {ok}/6")

# trace the queries that still fail at the two extreme weights
print("\n== tracing the sweep losses ==")
for w_kw in (1.0, 0.1):
    w_vec = 1.0 - w_kw
    print(f"-- w_kw={w_kw} (vec={w_vec:.1f}): exact-code queries that still fail --")
    for q, gold in CODE_QUERIES:
        s = QS[q]
        kw = KWS[q]
        hyb = w_vec * s + w_kw * kw
        top = int(np.argmax(hyb))
        if top == gold:
            continue
        print(f"  {q!r} gold={gold} loses to doc {top}: {DOCS[top]!r}")
        print(f"    kw[gold]={kw[gold]:.2f} kw[doc{top}]={kw[top]:.2f} | "
              f"vec[gold]={s[gold]:.3f} vec[doc{top}]={s[top]:.3f} | "
              f"hyb[gold]={hyb[gold]:.3f} hyb[doc{top}]={hyb[top]:.3f}")
        if kw[gold] == kw[top]:
            print(f"    why: keyword TIE at {kw[gold]:.2f}; argmax picks the earlier doc in the corpus")

# main run at the chosen weights
run(CODE_QUERIES, 0.3, 0.7, "exact-code queries")
run(SEM_QUERIES, 0.3, 0.7, "semantic queries (does hybrid hurt?)")
