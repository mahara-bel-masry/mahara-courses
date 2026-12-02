# does PDF extraction preserve the source Arabic text? checks each source line against the extracted text
# source lines duplicated from build_c2l2b.py so this check never rebuilds the corpus
import os
from ingest_c2l2b import extract, CORPUS
DOCS = {
 "visa": ["طلب التأشيرة بيتقدم قبل السفر بتلات أسابيع على الأقل.", "الأوراق المطلوبة جواز ساري وصورة شخصية وحجز فندق.", "الرسوم بتتدفع للسفارة مش للمكتب."],
 "bags": ["الشنطة المسجلة لحد عشرين كيلو في الرحلات الداخلية.", "الشنطة اليد لازم تدخل تحت الكرسي.", "السوايل في الشنطة اليد في زجاجات صغيرة بس."],
 "insure": ["التأمين السفري اختياري وبيتحسب بعدد الأيام.", "بيغطي الطوارئ الطبية وضياع الشنط.", "الأمراض اللي كانت موجودة قبل الحجز مش مغطاة."],
 "cancel": ["الإلغاء قبل سبعة أيام من الرحلة بيرجّع الفلوس كاملة.", "الإلغاء في آخر تلات أيام بيخصم نص التكلفة.", "حجوزات الطيران ليها شروط شركة الطيران نفسها."],
 "hotel": ["تسجيل الدخول في الفندق من الساعة تلاتة العصر.", "الخروج قبل الساعة اتناشر الضهر.", "الفطار مشمول في الأسعار اللي بنعرضها."],
 "contact": ["المكتب مفتوح من عشرة الصبح لسبعة المسا.", "الطوارئ في الرحلة على رقم واتساب مخصوص.", "الرد على الإيميل خلال يوم عمل واحد."],
}
for did in ("visa", "bags", "insure"):
    got = extract(os.path.join(CORPUS, did + ".pdf"))
    paras = DOCS[did]
    print("== %s.pdf ==" % did)
    print("source first line: %s" % paras[0])
    ok = sum(1 for p in paras if p in got)
    print("source lines found intact in extracted text: %d/%d" % (ok, len(paras)))
    print("extracted first line: %s" % got.split("\n")[0])
for did in ("cancel", "hotel", "contact"):
    got = extract(os.path.join(CORPUS, did + ".html"))
    paras = DOCS[did]
    ok = sum(1 for p in paras if p in got)
    print("== %s.html == source lines found intact: %d/%d" % (did, ok, len(paras)))
