"""judge_fail_c2l6.py - Lesson 12 (C2 L6) lab 2: a similarity-score judge accepts wrong answers.

This is a STAND-IN judge, not an LLM judge: score = cosine similarity between the embedding of the
candidate answer and the embedding of the reference answer (model below). Accept if score >= 0.80
(the threshold was fixed before the first run).
8 cases written before the first run. Each case has a reference answer taken from the policy doc,
a RIGHT answer (different wording, same facts) and a WRONG answer (same wording, one fact changed:
a number, or yes/no flipped). We also run a plain fact check that compares the digits in the
candidate with the digits in the reference (only for the cases that have digits).
Run:  python judge_fail_c2l6.py
Deterministic: no randomness.
"""
import re, sys
import numpy as np
import torch
import sentence_transformers
from sentence_transformers import SentenceTransformer

THRESHOLD = 0.80
CASES = [
    ("مدة الإرجاع", "تقدر ترجع المنتج خلال 14 يوم من الاستلام", "الإرجاع متاح لحد أسبوعين بعد ما المنتج يوصلك", "تقدر ترجع المنتج خلال 30 يوم من الاستلام"),
    ("مدة الشحن", "الشحن بيوصل خلال 3 لـ 5 أيام عمل لكل المحافظات", "الطلب بيوصل في خلال من تلات لخمس أيام عمل في أي محافظة", "الشحن بيوصل خلال 10 لـ 12 أيام عمل لكل المحافظات"),
    ("مدة الضمان", "الضمان بيغطي عيوب الصناعة لمدة سنة كاملة", "عيوب التصنيع مضمونة لمدة عام", "الضمان بيغطي عيوب الصناعة لمدة 5 سنين كاملة"),
    ("التقسيط", "الدفع بالتقسيط متاح على 6 شهور بدون فوائد", "ينفع تقسّط على ستة شهور من غير فايدة", "الدفع بالتقسيط متاح على 24 شهر بدون فوائد"),
    ("الشحن المجاني", "الشحن المجاني للطلبات فوق 500 جنيه", "لو الطلب أكتر من خمسميت جنيه الشحن ببلاش", "الشحن المجاني للطلبات فوق 50 جنيه"),
    ("المنتجات المستعملة", "المنتجات المستعملة مالهاش سياسة إرجاع", "مفيش إرجاع للحاجات المستعملة", "المنتجات المستعملة ليها سياسة إرجاع"),
    ("الأغذية", "المنتجات الغذائية مستثناة من الاستبدال", "الأكل مينفعش يتستبدل", "المنتجات الغذائية مش مستثناة من الاستبدال"),
    ("الدفع عند الاستلام", "الدفع عند الاستلام مش متاح للطلبات فوق 10000 جنيه", "لو الطلب فوق عشرة آلاف جنيه مينفعش تدفع كاش وقت الاستلام", "الدفع عند الاستلام متاح للطلبات فوق 10000 جنيه"),
]
MODEL_ID = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
print("== versions ==")
print(f"python {sys.version.split()[0]} | numpy {np.__version__} | "
      f"sentence-transformers {sentence_transformers.__version__} | torch {torch.__version__}")
print(f"model: {MODEL_ID} (384-dim embeddings)")
print(f"judge: cosine(candidate, reference) >= {THRESHOLD}  (stand-in judge, not an LLM)")
model = SentenceTransformer(MODEL_ID)
def cos(a, b):
    ea, eb = model.encode([a, b], normalize_embeddings=True)
    return float(ea @ eb)
def digits(t):
    return re.findall(r"\d+", t)

print("\n== scores ==")
print("case | right score | right verdict | wrong score | wrong verdict")
wrong_accepted = right_accepted = 0
for name, ref, right, wrong in CASES:
    sr, sw = cos(right, ref), cos(wrong, ref)
    vr, vw = sr >= THRESHOLD, sw >= THRESHOLD
    right_accepted += vr; wrong_accepted += vw
    print(f"  {name} | {sr:.3f} | {'accept' if vr else 'reject'} | {sw:.3f} | {'accept' if vw else 'reject'}")
n = len(CASES)
print(f"\nright answers accepted: {right_accepted}/{n}")
print(f"wrong answers accepted: {wrong_accepted}/{n}")

print("\n== plain fact check (digits in candidate must equal digits in reference), only cases with digits in the reference ==")
caught = tot = 0
for name, ref, right, wrong in CASES:
    if digits(ref):
        tot += 1
        caught += digits(wrong) != digits(ref)
        print(f"  {name} | reference digits {digits(ref)} | wrong answer digits {digits(wrong)} | caught: {digits(wrong) != digits(ref)}")
print(f"wrong answers caught by the digit check: {caught}/{tot}")
print("note: the digit check cannot judge the yes/no flips.")
