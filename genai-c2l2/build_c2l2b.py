# builds the invented corpus once; the shipped files are what the other scripts read
import os, shutil, subprocess
import pymupdf
ROOT = os.path.dirname(os.path.abspath(__file__)); CORPUS = os.path.join(ROOT, "corpus")
DOCS = {
 "visa": ("تأشيرة السفر", ["طلب التأشيرة بيتقدم قبل السفر بتلات أسابيع على الأقل.", "الأوراق المطلوبة جواز ساري وصورة شخصية وحجز فندق.", "الرسوم بتتدفع للسفارة مش للمكتب."]),
 "cancel": ("إلغاء الحجز", ["الإلغاء قبل سبعة أيام من الرحلة بيرجّع الفلوس كاملة.", "الإلغاء في آخر تلات أيام بيخصم نص التكلفة.", "حجوزات الطيران ليها شروط شركة الطيران نفسها."]),
 "bags": ("الشنط", ["الشنطة المسجلة لحد عشرين كيلو في الرحلات الداخلية.", "الشنطة اليد لازم تدخل تحت الكرسي.", "السوايل في الشنطة اليد في زجاجات صغيرة بس."]),
 "hotel": ("الفنادق", ["تسجيل الدخول في الفندق من الساعة تلاتة العصر.", "الخروج قبل الساعة اتناشر الضهر.", "الفطار مشمول في الأسعار اللي بنعرضها."]),
 "insure": ("التأمين", ["التأمين السفري اختياري وبيتحسب بعدد الأيام.", "بيغطي الطوارئ الطبية وضياع الشنط.", "الأمراض اللي كانت موجودة قبل الحجز مش مغطاة."]),
 "contact": ("التواصل", ["المكتب مفتوح من عشرة الصبح لسبعة المسا.", "الطوارئ في الرحلة على رقم واتساب مخصوص.", "الرد على الإيميل خلال يوم عمل واحد."]),
}
CSS = "body{direction:rtl;font-size:16px}"
def page(did, noisy):
    title, paras = DOCS[did]; body = "".join("<p>%s</p>" % p for p in paras)
    if noisy:
        return ('<html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>%s</style><script>var t=1;</script></head><body><nav>الرئيسية | الرحلات | اتصل بينا</nav>'
                '<h1>%s</h1>\n\n   %s\n<footer>كل الحقوق محفوظة</footer><script>console.log(1)</script></body></html>') % (CSS, title, body)
    return '<html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>%s</style></head><body><h1>%s</h1>%s</body></html>' % (CSS, title, body)
def to_pdf(did, name):
    h = os.path.join(ROOT, name + ".tmp.html"); open(h, "w", encoding="utf-8").write(page(did, False))
    subprocess.run(["/usr/bin/google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--print-to-pdf=" + os.path.join(CORPUS, name + ".pdf"), "file://" + h], check=True, capture_output=True)
    os.remove(h)
shutil.rmtree(CORPUS, ignore_errors=True); os.makedirs(CORPUS)
for did in ("visa", "bags", "insure"): to_pdf(did, did)
for did in ("cancel", "hotel", "contact"):
    open(os.path.join(CORPUS, did + ".html"), "w", encoding="utf-8").write(page(did, True))
shutil.copyfile(os.path.join(CORPUS, "visa.pdf"), os.path.join(CORPUS, "visa-copy.pdf"))
open(os.path.join(CORPUS, "cancel-old-site.html"), "w", encoding="utf-8").write(page("cancel", False).replace("<p>", "<div>").replace("</p>", "</div>"))
h = os.path.join(ROOT, "scan.tmp.html"); open(h, "w", encoding="utf-8").write(page("hotel", False)); tmp = os.path.join(ROOT, "scan.tmp.pdf")
subprocess.run(["/usr/bin/google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf=" + tmp, "file://" + h], check=True, capture_output=True)
pix = pymupdf.open(tmp)[0].get_pixmap(dpi=100); out = pymupdf.open(); pg = out.new_page(width=pix.width, height=pix.height)
pg.insert_image(pg.rect, pixmap=pix); out.save(os.path.join(CORPUS, "scan-hotel.pdf")); os.remove(h); os.remove(tmp)
open(os.path.join(CORPUS, "empty.html"), "w", encoding="utf-8").write('<html><body><nav>الرئيسية</nav><script>var x=1</script></body></html>')
print(sorted(os.listdir(CORPUS)))
