"""hybrid_heldout_c2l5.py - Lesson 11 (C2 L5) lab 2: do the hybrid numbers hold on questions we did not tune on?

Same 40-doc corpus as hybrid_sweep_c2l5.py (copied below, so this file runs alone).
The weight 0.7 was picked from the sweep on 6 code questions, so those 6 are
the tuning set. Here we score the same methods on questions written BEFORE
this file was first run and not used to pick any weight:
  4 held-out code questions (other order codes, other wording)
  4 held-out meaning questions (no code token at all)
Methods: vector only, keyword only, weighted sum (the lesson's w_kw), and
Reciprocal Rank Fusion with k=60 over the vector ranking and the keyword
ranking (keyword ranking = only docs with a keyword hit, ties by corpus order).

Run:  python hybrid_heldout_c2l5.py
Deterministic: no randomness; same library versions give the same log.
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


TUNE_CODE = [
    ("فين طلب ORD-1007؟", 37), ("ORD-1003", 33), ("عايز أعرف حالة ORD-1005", 35),
    ("طلبي ORD-1009 وصل؟", 39), ("ORD-1001", 31), ("بتابع شحنة ORD-1004", 34),
]
HELD_CODE = [
    ("ORD-1000 وصل ولا لسه؟", 30),
    ("عايز أتأكد من الطلب ORD-1002", 32),
    ("حالة الأوردر ORD-1006 إيه؟", 36),
    ("ORD-1008", 38),
]
HELD_SEM = [
    ("الشحن بياخد كام يوم؟", 1),
    ("الضمان بيغطي إيه؟", 3),
    ("ينفع أدفع على أقساط؟", 7),
    ("المنتج وصلني مكسور أعمل إيه؟", 5),
]

def kw_score(query, doc):
    terms = [t for t in re.findall(r"[A-Za-z0-9ء-ي-]+", query) if len(t) >= 2]
    if not terms:
        return 0.0
    hits = sum(1 for t in terms if t in doc)
    return hits / len(terms)


MODEL_ID = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
print("== versions ==")
print(f"python {sys.version.split()[0]} | numpy {np.__version__} | "
      f"sentence-transformers {sentence_transformers.__version__} | torch {torch.__version__}")
print(f"model: {MODEL_ID} (384-dim embeddings)")
model = SentenceTransformer(MODEL_ID)
E = model.encode(DOCS, normalize_embeddings=True)

def ranks_vec(q):
    s = model.encode([q], normalize_embeddings=True)[0] @ E.T
    return s, list(np.argsort(-s, kind="stable"))

def kw_list(q):
    k = np.array([kw_score(q, d) for d in DOCS])
    order = [int(i) for i in np.argsort(-k, kind="stable") if k[i] > 0]
    return k, order

def rrf(lists, k=60):
    sc = {}
    for lst in lists:
        for r, d in enumerate(lst, start=1):
            sc[d] = sc.get(d, 0.0) + 1.0 / (k + r)
    best = max(sc.values())
    tops = sorted(d for d, v in sc.items() if v == best)
    return tops[0], len(tops)

def evaluate(name, qs, w_kw):
    res = {"vector": 0, "keyword": 0, "weighted": 0, "rrf": 0}
    ties = 0
    print(f"\n== {name} ({len(qs)} questions, weighted w_kw={w_kw}) ==")
    for q, gold in qs:
        s, vl = ranks_vec(q)
        k, kl = kw_list(q)
        v_top = int(vl[0])
        k_top = kl[0] if kl else -1
        w_top = int(np.argmax((1 - w_kw) * s + w_kw * k))
        r_top, nt = rrf([[int(x) for x in vl], kl])
        ties += nt > 1
        res["vector"] += v_top == gold
        res["keyword"] += k_top == gold
        res["weighted"] += w_top == gold
        res["rrf"] += r_top == gold
        f = lambda t: "OK" if t == gold else "MISS"
        print(f"  {q!r} gold={gold} | vector {v_top} {f(v_top)} | keyword {k_top} {f(k_top)} | "
              f"weighted {w_top} {f(w_top)} | rrf {r_top} {f(r_top)}" + (f" (rrf tie of {nt})" if nt > 1 else ""))
    n = len(qs)
    print("  recall@1: " + " | ".join(f"{m} {c}/{n}" for m, c in res.items()))
    return res

evaluate("tuning code questions (used to pick the weight)", TUNE_CODE, 0.7)
evaluate("held-out code questions", HELD_CODE, 0.7)
evaluate("held-out meaning questions", HELD_SEM, 0.7)

print("\n== weight sweep on held-out code questions ==")
print("w_kw | recall@1 (of 4)")
for w10 in range(0, 11):
    w = w10 / 10.0
    ok = 0
    for q, gold in HELD_CODE:
        s, _ = ranks_vec(q)
        k, _ = kw_list(q)
        ok += int(np.argmax((1 - w) * s + w * k)) == gold
    print(f"  {w:.1f} | {ok}/4")
print("\n== weight sweep on held-out meaning questions ==")
print("w_kw | recall@1 (of 4)")
for w10 in range(0, 11):
    w = w10 / 10.0
    ok = 0
    for q, gold in HELD_SEM:
        s, _ = ranks_vec(q)
        k, _ = kw_list(q)
        ok += int(np.argmax((1 - w) * s + w * k)) == gold
    print(f"  {w:.1f} | {ok}/4")
