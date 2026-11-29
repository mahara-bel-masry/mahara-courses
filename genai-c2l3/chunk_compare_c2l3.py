# C2 L3 lab: same documents, same questions, same model, same index. Only the chunking step changes.
import re, sys, platform
import numpy as np, faiss
from sentence_transformers import SentenceTransformer

DOCS = {
 "returns": [
  "سياسة الإرجاع بتسري على كل المنتجات اللي اتباعت من الموقع أو من الفروع.",
  "تقدر ترجع المنتج خلال 14 يوم من تاريخ الاستلام لو لسه في علبته الأصلية.",
  "لازم المنتج يكون من غير أي استخدام وبكل ملحقاته وهداياه.",
  "المنتجات المفتوحة بتتقبل بس لو فيها عيب مصنعي واضح.",
  "الأجهزة اللي اتفتح سيلها مش بتترجع إلا لو العيب اتأكد من الفني.",
  "لو الإرجاع من الموقع، المندوب بيستلم المنتج من عنوانك من غير رسوم.",
  "الفلوس بترجع على نفس وسيلة الدفع خلال 7 أيام عمل بعد ما المخزن يستلم المنتج.",
  "لو دفعت كاش، الفلوس بترجع في محفظة إلكترونية على رقم موبايلك.",
  "مصاريف الشحن الأصلية مش بترجع إلا لو الغلط من عندنا.",
  "بنبعتلك رسالة بعد ما المخزن يفحص المنتج عشان نأكد القرار.",
 ],
 "shipping": [
  "الشحن بيتم من مخازننا في القاهرة لكل محافظات مصر.",
  "الشحن مجاني للطلبات اللي فوق 500 جنيه، وتحت كده بيتحسب 40 جنيه.",
  "الطلب بيوصل خلال 3 لـ 5 أيام عمل داخل القاهرة والجيزة.",
  "المحافظات التانية ممكن تاخد لحد 7 أيام عمل حسب شركة الشحن.",
  "بنبعتلك رقم تتبع على موبايلك أول ما الطلب يخرج من المخزن.",
  "المندوب بيتصل بيك قبل التوصيل بساعة على الأقل.",
  "لو مكنتش موجود، المندوب بيحاول يوصل مرتين تانيين في أيام مختلفة.",
  "بعد المحاولة التالتة الطلب بيرجع للمخزن وبنتواصل معاك.",
  "ممكن تغيّر عنوان التوصيل قبل خروج الطلب من المخزن بس.",
  "الأوردرات الكبيرة فوق 30 كيلو بتتشحن بسعر تاني بنقولهولك وقت الطلب.",
 ],
 "warranty": [
  "الضمان بيغطي عيوب التصنيع بس ومش بيغطي سوء الاستخدام.",
  "الأجهزة الإلكترونية عليها ضمان سنتين من تاريخ الشراء.",
  "الأجهزة المنزلية الكبيرة عليها ضمان خمس سنين على الموتور.",
  "الضمان مبيغطيش الكسر أو السوائل أو الصدمات.",
  "لازم تقدم الفاتورة الأصلية عشان تستفيد من الضمان.",
  "لو الجهاز اتصلح في الضمان، مدة الضمان مش بتتمدد.",
  "الإصلاح بياخد من 7 لـ 14 يوم عمل حسب قطعة الغيار.",
  "لو القطعة مش موجودة، بنستبدل الجهاز بجهاز مماثل أو بنرجع قيمته.",
  "الإكسسوارات زي الشواحن والسماعات عليها ضمان 6 شهور بس.",
  "تقدر تتأكد من ضمان جهازك برقمه التسلسلي من صفحة حسابك.",
 ],
 "payment": [
  "بنقبل الدفع كاش عند الاستلام وبالكروت البنكية وبالمحافظ الإلكترونية.",
  "الدفع كاش عند الاستلام متاح للطلبات لحد 10000 جنيه.",
  "الدفع بالتقسيط متاح على 6 أو 12 شهر للطلبات فوق 2000 جنيه.",
  "التقسيط بيحتاج كارت ائتماني من بنك متعاون معانا.",
  "مفيش فوايد على التقسيط 6 شهور، والـ 12 شهر فيها مصاريف إدارية 3%.",
  "كل عمليات الدفع بالكارت بتتأكد برسالة على موبايلك.",
  "لو العملية فشلت وفلوسك اتخصمت، بتترد تلقائيًا خلال 5 أيام عمل.",
  "الفاتورة بتتبعت على الإيميل بعد تأكيد الدفع.",
  "مش بنحفظ بيانات الكارت عندنا، بتتحفظ عند مزود الدفع.",
  "ممكن تدفع جزء بالكارت وجزء كاش في نفس الطلب.",
 ],
 "privacy": [
  "إحنا بنجمع الحد الأدنى من البيانات عشان نوصّل الطلب ونتواصل معاك.",
  "بنحتفظ ببيانات الطلب 24 شهر بعد آخر عملية شراء.",
  "تقدر تطلب مسح بياناتك في أي وقت من صفحة حسابك.",
  "المسح بيتم خلال 30 يوم من الطلب.",
  "الفواتير بنحتفظ بيها 5 سنين لأن القانون بيطلب كده.",
  "مبنبيعش بياناتك لأي جهة تانية.",
  "بنشارك العنوان ورقم الموبايل بس مع شركة الشحن لتوصيل طلبك.",
  "الكوكيز بتتحفظ عشان سلة المشتريات بس، ومفيش إعلانات خارجية.",
  "لو حصل تسريب بيانات، هنبلغك خلال 72 ساعة.",
  "تقدر تنزّل نسخة من بياناتك من صفحة حسابك.",
 ],
 "support": [
  "خدمة العملاء شغالة من 9 الصبح لـ 9 بالليل كل يوم عدا الجمعة.",
  "تقدر تبعت شكوى من التطبيق وبنرد خلال 48 ساعة.",
  "الرقم الموحد 16000 والمكالمة بتتحسب بسعر المكالمة المحلية.",
  "المحادثة على الموقع متاحة من 10 الصبح لـ 6 المسا.",
  "الشكاوى المستعجلة زي الطلب اللي اتأخر أكتر من أسبوع بتتحول لمشرف.",
  "المشرف بيتواصل معاك خلال 24 ساعة من تحويل الشكوى.",
  "لازم تذكر رقم الطلب في أي شكوى عشان نلاقيه بسرعة.",
  "بنحتفظ بتسجيل المكالمات 90 يوم لتحسين الخدمة.",
  "ممكن تقيّم الخدمة بعد كل مكالمة برسالة قصيرة.",
  "الفروع بتستقبل الشكاوى كمان في ساعات عملها.",
 ],
}
# (question, gold doc, gold sentence index): the answer lives in exactly one sentence
QUESTIONS = [
 ("المنتج اتفتح ولقيته بايظ ينفع أرجعه", "returns", 3),
 ("الفلوس هترجعلي بعد قد إيه من ما المخزن يستلم", "returns", 6),
 ("لو اشتريت بأقل من 500 جنيه هدفع كام شحن", "shipping", 1),
 ("لو مكنتش في البيت والمندوب جه إيه اللي بيحصل", "shipping", 6),
 ("الغسالة الموتور بتاعها متضمن لحد إمتى", "warranty", 2),
 ("سماعة اشتريتها من 8 شهور باظت هتتصلح", "warranty", 8),
 ("التقسيط على سنة فيه مصاريف", "payment", 4),
 ("سحبوا فلوسي والعملية ما كملتش", "payment", 6),
 ("هتمسحوا بياناتي بعد قد إيه لو طلبت", "privacy", 3),
 ("هتقولولي لو الداتا اتسربت", "privacy", 8),
 ("الشكوى المستعجلة بتتحل في قد إيه", "support", 5),
 ("هل المكالمات بتتسجل وبتتحفظ قد إيه", "support", 7),
]

def fixed(text, size, overlap=0):
    step = size - overlap
    return [text[i:i + size] for i in range(0, len(text), step) if text[i:i + size].strip()]

def by_sentence(sents):
    return list(sents)

def sent_groups(sents, n):
    return [" ".join(sents[i:i + n]) for i in range(0, len(sents), n)]

METHODS = [
 ("fixed-100",          lambda s: fixed(" ".join(s), 100)),
 ("fixed-200",          lambda s: fixed(" ".join(s), 200)),
 ("fixed-400",          lambda s: fixed(" ".join(s), 400)),
 ("fixed-200+overlap50", lambda s: fixed(" ".join(s), 200, 50)),
 ("by-sentence",        by_sentence),
 ("3-sentence-groups",  lambda s: sent_groups(s, 3)),
]

if __name__ == "__main__":
    import importlib.metadata as md
    print("python %s | faiss %s | sentence-transformers %s | model paraphrase-multilingual-MiniLM-L12-v2 | cpu" %
          (platform.python_version(), faiss.__version__, md.version("sentence-transformers")))
    model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", device="cpu")
    print("max_seq_length %d tokens | docs %d | sentences %d | questions %d" %
          (model.max_seq_length, len(DOCS), sum(len(v) for v in DOCS.values()), len(QUESTIONS)))
    Q = model.encode([q for q, _, _ in QUESTIONS], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
    detail = {}
    summary = []
    for name, fn in METHODS:
        chunks = []  # (doc, text)
        for d, sents in DOCS.items():
            for t in fn(sents):
                chunks.append((d, t))
        texts = [t for _, t in chunks]
        E = model.encode(texts, normalize_embeddings=True, convert_to_numpy=True).astype("float32")
        index = faiss.IndexFlatIP(E.shape[1]); index.add(E)
        S, I = index.search(Q, len(chunks))
        over = sum(1 for t in texts if len(model.tokenizer(t)["input_ids"]) > model.max_seq_length)
        cut = sum(1 for d, sents in DOCS.items() for s in sents if not any(s in t for dd, t in chunks if dd == d))
        a1 = a3 = d1 = d3 = 0; rr = 0.0; ranks = []
        for (q, gd, gi), ii in zip(QUESTIONS, I):
            gs = DOCS[gd][gi]
            ar = next((r + 1 for r, c in enumerate(ii) if gs in chunks[c][1]), None)
            dr = next((r + 1 for r, c in enumerate(ii) if chunks[c][0] == gd), None)
            ranks.append(ar)
            if ar == 1: a1 += 1
            if ar is not None and ar <= 3: a3 += 1
            if dr == 1: d1 += 1
            if dr is not None and dr <= 3: d3 += 1
            if ar: rr += 1.0 / ar
        n = len(QUESTIONS)
        summary.append((name, len(chunks), sum(len(t) for t in texts) / len(texts), over, cut, a1, a3, d1, d3, rr / n, E.shape[1] * 4 * len(chunks)))
        detail[name] = ranks
    print()
    print("%-20s %6s %8s %9s %12s %9s %9s %9s %9s %6s %10s" % ("method", "chunks", "avg_chars", "over_128", "sent_not_whole", "ans@1", "ans@3", "doc@1", "doc@3", "MRR", "index_bytes"))
    for r in summary:
        print("%-20s %6d %8.1f %9d %12d %7d/12 %7d/12 %7d/12 %7d/12 %6.3f %10d" % r)
    print()
    print("rank of the first chunk that contains the whole answer sentence ('-' = no chunk contains it):")
    names = [m for m, _ in METHODS]
    print("%-4s " % "Q" + " ".join("%-19s" % n for n in names))
    for k in range(len(QUESTIONS)):
        print("Q%02d  " % (k + 1) + " ".join("%-19s" % (detail[n][k] if detail[n][k] else "-") for n in names))
