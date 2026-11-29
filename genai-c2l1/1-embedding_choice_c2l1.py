"""embedding_choice_c2l1.py - Course 2 Lesson 1 lab: pick an embeddings model by recall.

One file, one experiment, one log. 30 policy documents (Egyptian Arabic),
10 questions whose gold document is known, written to share as few words as
possible with the gold document. Two models are scored on the same data:
recall@1, recall@3, MRR, plus the rank each model gave the gold document.

Run:  HF_HUB_OFFLINE=1 python embedding_choice_c2l1.py
No randomness: same library versions give the same numbers.
"""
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

QUESTIONS = [
    ("ممكن أرجّع اللي اشتريته لو معجبنيش؟", 0),
    ("الأوردر هيوصلني بعد قد إيه؟", 1),
    ("أقدر أدفع بالفيزا؟", 2),
    ("الجهاز لو باظ بسبب عيب في التصنيع هتصلحوه؟", 3),
    ("عايز أنقل التوصيل لبيت تاني قبل ما الأوردر يتحرك", 4),
    ("المنتج وصلني مكسور من الشحن، مين يتحمل التكلفة؟", 5),
    ("ينفع أقسّط على شهور من غير زيادة؟", 7),
    ("غيرت رأيي وعايز ألغي قبل ما يتشحن", 9),
    ("الفلوس هترجعلي إمتى لما أسترد؟", 10),
    ("في توصيل في نفس اليوم للقاهرة؟", 11),
]
MODELS = ["sentence-transformers/all-MiniLM-L6-v2",
          "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"]

print("python", sys.version.split()[0], "| sentence-transformers", sentence_transformers.__version__,
      "| torch", torch.__version__, "| numpy", np.__version__)
print("docs", len(DOCS), "| questions", len(QUESTIONS), "| language: Egyptian Arabic")
for name in MODELS:
    m = SentenceTransformer(name, device="cpu")
    d = m.encode(DOCS, normalize_embeddings=True)
    q = m.encode([x for x, _ in QUESTIONS], normalize_embeddings=True)
    sims = q @ d.T
    ranks = []
    misses = []
    print("\n== " + name.split("/")[-1], "| dim", d.shape[1])
    for i, (text, gold) in enumerate(QUESTIONS):
        order = np.argsort(-sims[i], kind="stable")
        r = int(np.where(order == gold)[0][0]) + 1
        ranks.append(r)
        print(f"Q{i+1:02d} gold=doc{gold:02d} rank={r:2d} top1=doc{int(order[0]):02d} score_gold={sims[i][gold]:.3f}")
        if r > 1:
            misses.append(f"Q{i+1:02d} gold = {DOCS[gold]}")
            misses.append(f"Q{i+1:02d} top1 = {DOCS[int(order[0])]}")
    r1 = sum(r <= 1 for r in ranks); r3 = sum(r <= 3 for r in ranks)
    mrr = sum(1 / r for r in ranks) / len(ranks)
    print(f"recall@1 {r1}/10 | recall@3 {r3}/10 | MRR {mrr:.3f}")
    print("-- misses (rank above 1): gold document and the document ranked first --")
    for line in misses:
        print(line)
    print(f"index size: {d.shape[0]} docs x {d.shape[1]} dims x 4 bytes = {d.shape[0]*d.shape[1]*4} bytes ({d.dtype})")
print("\nPASS: lab finished")
