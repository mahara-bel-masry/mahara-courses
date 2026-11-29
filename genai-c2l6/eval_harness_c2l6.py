"""eval_harness_c2l6.py - Lesson 12 (C2 L6) lab 1: a repeatable retrieval evaluation with recall@k and MRR.

Same 40-doc corpus as hybrid_heldout_c2l5.py (copied below, so this file runs alone).
Golden set: 18 questions, each with ONE gold document chosen by the author before this file was first run.
  6 tuning code questions (the weight 0.7 was picked on these in Lesson 11, so they are NOT a fair test)
  4 held-out code questions and 4 held-out meaning questions (Lesson 11)
  4 new meaning questions written for this lesson
Systems: vector only, keyword only (simple term-hit count, NOT BM25), weighted hybrid with w_kw=0.7.
Metrics per question: rank of the gold doc (1 = first, 0 = not found in the list); recall@1, recall@3, recall@5, MRR.
The keyword list holds only docs with a hit, ties in corpus order, so gold can be missing from it.
Last part: the run repeats the evaluation and prints a sha256 of the per-question ranks, so two runs can be compared.

Run:  python eval_harness_c2l6.py
Deterministic: no randomness; same library versions give the same log.
"""
import re, sys, hashlib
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



GOLDEN = [
    ("tuning", "فين طلب ORD-1007؟", 37), ("tuning", "ORD-1003", 33), ("tuning", "عايز أعرف حالة ORD-1005", 35),
    ("tuning", "طلبي ORD-1009 وصل؟", 39), ("tuning", "ORD-1001", 31), ("tuning", "بتابع شحنة ORD-1004", 34),
    ("held-code", "ORD-1000 وصل ولا لسه؟", 30), ("held-code", "عايز أتأكد من الطلب ORD-1002", 32),
    ("held-code", "حالة الأوردر ORD-1006 إيه؟", 36), ("held-code", "ORD-1008", 38),
    ("held-meaning", "الشحن بياخد كام يوم؟", 1), ("held-meaning", "الضمان بيغطي إيه؟", 3),
    ("held-meaning", "ينفع أدفع على أقساط؟", 7), ("held-meaning", "المنتج وصلني مكسور أعمل إيه؟", 5),
    ("new-meaning", "ينفع أغير عنوان التوصيل؟", 4), ("new-meaning", "الفلوس بترجع إزاي لو استرجعت؟", 10),
    ("new-meaning", "فيه صيانة معتمدة؟", 13), ("new-meaning", "أقدر أستبدل بمقاس تاني؟", 20),
]
W_KW = 0.7
MODEL_ID = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

def kw_score(query, doc):
    terms = [t for t in re.findall(r"[A-Za-z0-9ء-ي-]+", query) if len(t) >= 2]
    if not terms:
        return 0.0
    return sum(1 for t in terms if t in doc) / len(terms)

print("== versions ==")
print(f"python {sys.version.split()[0]} | numpy {np.__version__} | "
      f"sentence-transformers {sentence_transformers.__version__} | torch {torch.__version__}")
print(f"model: {MODEL_ID} (384-dim embeddings)")
model = SentenceTransformer(MODEL_ID)
E = model.encode(DOCS, normalize_embeddings=True)

def rank_lists(q):
    s = model.encode([q], normalize_embeddings=True)[0] @ E.T
    vec = [int(i) for i in np.argsort(-s, kind="stable")]
    k = np.array([kw_score(q, d) for d in DOCS])
    kwl = [int(i) for i in np.argsort(-k, kind="stable") if k[i] > 0]
    hyb = [int(i) for i in np.argsort(-((1 - W_KW) * s + W_KW * k), kind="stable")]
    return {"vector": vec, "keyword": kwl, "hybrid": hyb}

def rank_of(lst, gold):
    return lst.index(gold) + 1 if gold in lst else 0

def evaluate(subset):
    out = {}
    for sysname in ("vector", "keyword", "hybrid"):
        ranks = [RANKS[(q, sysname)] for g, q, gold in subset]
        n = len(ranks)
        r1 = sum(1 for r in ranks if r == 1)
        r3 = sum(1 for r in ranks if 1 <= r <= 3)
        r5 = sum(1 for r in ranks if 1 <= r <= 5)
        mrr = sum(1.0 / r for r in ranks if r > 0) / n
        out[sysname] = (r1, r3, r5, mrr, n)
    return out

def run_all():
    ranks = {}
    for g, q, gold in GOLDEN:
        rl = rank_lists(q)
        for sysname, lst in rl.items():
            ranks[(q, sysname)] = rank_of(lst, gold)
    return ranks

RANKS = run_all()
print("\n== per-question rank of the gold doc (0 = gold not in the list) ==")
print("group | question | gold | vector | keyword | hybrid")
for g, q, gold in GOLDEN:
    print(f"  {g} | {q!r} | {gold} | {RANKS[(q,'vector')]} | {RANKS[(q,'keyword')]} | {RANKS[(q,'hybrid')]}")

def show(title, subset):
    res = evaluate(subset)
    n = len(subset)
    print(f"\n== {title} ({n} questions) ==")
    print("system | recall@1 | recall@3 | recall@5 | MRR")
    for s, (r1, r3, r5, mrr, _) in res.items():
        print(f"  {s} | {r1}/{n} | {r3}/{n} | {r5}/{n} | {mrr:.3f}")

show("all questions", GOLDEN)
show("tuning code questions only (weight was picked here)", [x for x in GOLDEN if x[0] == "tuning"])
show("held-out and new questions only (12)", [x for x in GOLDEN if x[0] != "tuning"])
show("meaning questions only (8)", [x for x in GOLDEN if x[0].endswith("meaning")])
show("code questions only (10)", [x for x in GOLDEN if "code" in x[0] or x[0] == "tuning"])

print("\n== why MRR and recall@1 differ: questions where hybrid gold rank is not 1 ==")
for g, q, gold in GOLDEN:
    r = RANKS[(q, "hybrid")]
    if r != 1:
        print(f"  {q!r} gold={gold} hybrid rank {r} -> reciprocal rank {(1.0 / r if r else 0.0):.3f}")

print("\n== repeat the whole evaluation and compare ==")
def digest(ranks):
    s = ";".join(f"{q}|{sn}|{ranks[(q, sn)]}" for g, q, gold in GOLDEN for sn in ("vector", "keyword", "hybrid"))
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]
d1 = digest(RANKS)
d2 = digest(run_all())
print(f"  ranks digest run A {d1} | run B {d2} | identical: {d1 == d2}")

print("\n== a setting change (the weight) shows up in the metric ==")
saved = W_KW
for w in (0.0, 0.3, 0.7, 1.0):
    W_KW = w
    r = run_all()
    held = [x for x in GOLDEN if x[0] != "tuning"]
    r1 = sum(1 for g, q, gold in held if r[(q, 'hybrid')] == 1)
    mrr = sum(1.0 / r[(q, 'hybrid')] for g, q, gold in held if r[(q, 'hybrid')] > 0) / len(held)
    print(f"  w_kw={w:.1f} | held-out+new recall@1 {r1}/{len(held)} | MRR {mrr:.3f}")
W_KW = saved
