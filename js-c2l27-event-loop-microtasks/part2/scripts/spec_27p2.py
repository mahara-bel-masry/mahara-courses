import glob, os

TAG = "l27p2"
DIR = "/downloads/l27p2/build"
L = "الكورس التاني - الدرس 27"
H = "حلقة الأحداث - الجزء 2 من 2"
VOICE = "/downloads/l27p2/build/voice/l27"
EXT = "wav"
SCR = "/downloads/l27p2/build/script"

FOOTS = {"default": "الحزمة متجمّدة من الجزء الأول، وكل ناتج من تشغيلة حقيقية على Node محفوظة"}
os.environ.setdefault("FOOTER_TEXT", FOOTS["default"])

OUT = {f[:-4] + ".cjs": f[:-4] for f in os.listdir(f"{DIR}/run") if f.endswith(".out")}


def out_slice(fn, a, b, i, nparas):
    f = OUT.get(fn)
    if not f:
        return None
    rows = [y for y in open(f"{DIR}/run/{f}.out", encoding="utf-8").read().split("\n") if y.strip()]
    n = len(rows)
    k = min(3, n)
    st = int(n * i / max(1, nparas))
    st = min(st, max(0, n - k))
    return (f, st, st + k)


# card specs per section:
#   ("card", title, items[, k])   bulleted card
#   ("map",  title, items)        part map
#   ("code", file, (a, b), cap)   code window + output slice
SEC = {
    1: [("map", "الجزء التاني: الوقت من جوه الطابور",
         ["التايمر بيتأخر ليه",
          "إلغاء الطلب قبل التنفيذ",
          "التجويع والتكرار والتراكم",
          "إزاي تقيس التأخير",
          "مراجعة كود فيه تايمرات"])],
    2: [("card", "التايمر طلب مش وعد بالوقت",
         ["الوقت المكتوب أقرب لحظة للتنفيذ",
          "التنفيذ بيحصل بعدها حسب شغل الطابور",
          "تايمر بصفر نُفذ في آخر سطر",
          "الفرق بيتحدد بكمية الشغل اللي قبله",
          "مفيش ضمان على لحظة التنفيذ"])],
    3: [("card", "الترتيب بين نوعين مش مضمون",
         ["التجربة الرابعة بتقارن تايمر بصفر مع المرحلة اللي بعد الكود",
          "الترتيب نتيجة المرحلة مش قاعدة",
          "متعتمدش على ترتيب بين نوعين",
          "طريقين للترتيب المضمون: نفس الطابور أو انتظار صريح"])],
    4: [("card", "التجويع",
         ["سلسلة ميكروتاسك طويلة قبل تايمر",
          "السلسلة وصلت لخمسة آلاف خطوة",
          "الرقم اللي مع التايمر خمسة آلاف كمان",
          "مهام عادية بتستنى ورى السلسلة",
          "أي شغل متزامن طويل بيأجل اللي بعده"])],
    5: [("card", "تقسيم الشغل",
         ["سلسلة واحدة طويلة مقابل دوارات",
          "كل دورة بتخلي الطابور ياخد فرصة",
          "التايمر بيستنى آخر خطوة في السلسلة",
          "القياس بيوريك الرقمين جنب بعض",
          "كل ما الشغل اتقسم، الفرص بتزيد"])],
    6: [("card", "الإلغاء",
         ["الطلب بيتشال من الطابور قبل التنفيذ",
          "الإلغاء بيمنع اللي لسه ماجاش",
          "مابيقدرش يوقف تنفيذ حصل خلاص",
          "حالة البحث: كل حرف بيلغي اللي قبله",
          "الإلغاء قرار مش تنظيف بعدين"])],
    7: [("card", "التكرار والتراكم",
         ["الطلب بيتحط كل مدة قبل ما اللي قبله ينفذ",
          "الشغل بيتنفذ ورا بعضه بأقصى سرعة",
          "الجهاز بيتحمل زيادة عن طاقته",
          "الحل: الطلب الجديد من جوه التنفيذ",
          "التراكم نتيجة الترتيب مش خطأ في الدالة"])],
    8: [("card", "القياس من غير رقم واحد",
         ["قراية واحدة بتقول لحظة مش اتجاه",
          "قيس زيادة عن حالة: فاضية، فيها شغل، فيها انتظار",
          "الفرق بين الحالات بيقول التأخير جاي من فين",
          "الحزمة بتطبع الترتيب مش الوقت",
          "قياس الوقت في درس تاني"])],
    9: [("code", "exp_timers.cjs", (1, 3), "تايمر بصفر ونداء المرحلة اللي بعد الكود وسطر متزامن"),
        ("card", "مراجعة كود فيه تايمرات",
         ["إيه اللي بينفذ قبل الطلب ده",
          "الطلب بيتلغي ولا بيفضل مستني",
          "فيه طلبات بتتحط من جوه التنفيذ",
          "فيه شغل متزامن طويل قبل الطلب",
          "الأربع أسئلة بتحدد الترتيب"])],
    10: [("code", "exp_report.cjs", (1, 10), "سبع حقائق، كل واحدة ليها سطر مطبوع في ملف تاني"),
         ("card", "الربط بين الحكم والتجربة",
          ["حكم الترتيب من التجربة الأولى",
           "الطابور الإضافي من التجربة التانية",
           "الترتيب غير المضمون من الرابعة",
           "التجويع من الخامسة",
           "الحقائق سبعة في ملف واحد"])],
    11: [("code", "exp_order.cjs", (1, 8), "التجربة الأولى: الترتيب الأساسي"),
         ("card", "اللاب: من الترتيب للتسليم",
          ["اكتب الترتيب قبل التشغيل",
           "قارن اللي كتبته بالناتج",
           "قارن طول السلسلة بالرقم اللي مع التايمر",
           "غيّر عدد الخطوات ورجّعها زي ما كانت",
           "شغّل التوليد وقارن البصمات"])],
    12: [("card", "الخلاصة",
          ["التايمر طلب في الطابور مش وعد بالوقت",
           "الترتيب بين نوعين مش مضمون",
           "التجويع بيأجل كل حاجة ورى سلسلة طويلة",
           "التقسيم بيرجع الفرص للطلبات المستنية",
           "الإلغاء بيشيل الطلب قبل التنفيذ",
           "الحزمة نفسها المتجمدة من الجزء الأول"])],
    13: [("card", "أسئلة وأجوبة",
          ["معنى الوقت المكتوب في التايمر",
           "إيه اللي بيأجل تايمر وقته صفر",
           "ليه الترتيب بين نوعين بيتغير",
           "إمتى تلغي الطلب",
           "إزاي تقيس التأخير"])],
    14: [("card", "ختام الجزء التاني",
          ["الدرس الجاي: سِت تايم أوت وسِت إنترفال",
           "مشاكل التايمر واحدة واحدة",
           "من غير افتراض إن التايمر دقيق",
           "اشترك في القناة"])],
}

PART_OF = [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 5, 5, 5]

TEXTS = []
CH = []
files = sorted(glob.glob(f"{SCR}/s[0-9][0-9].txt"))
assert len(files) == 14, len(files)
for ci, f in enumerate(files, 1):
    lines = [x for x in open(f, encoding="utf-8").read().split("\n") if x.strip()]
    nparas = len(lines)
    part = PART_OF[ci - 1]
    clips = [f"s{ci:02d}_{i + 1:02d}.{EXT}" for i in range(nparas)]
    specs = SEC[ci]
    paras = []
    for i in range(nparas):
        kind = specs[min(i, len(specs) - 1)] if len(specs) == 1 else specs[i % len(specs)]
        if kind[0] == "map":
            _, t, items = kind
            k = min(len(items), 1 + i * len(items) // max(1, nparas))
            paras.append(("map", t, items, k))
        elif kind[0] == "card":
            t, items = kind[1], kind[2]
            k = kind[3] if len(kind) > 3 else min(len(items), 1 + i * len(items) // max(1, nparas))
            paras.append(("card", t, items, k))
        else:
            _, fn, (a, b), cap = kind
            nn = b - a + 1
            act = [i % nn]
            paras.append(("code", fn, (a, b), nn, act, cap, out_slice(fn, a, b, i, nparas)))
    TEXTS.append(dict(mp3=clips, words=[len(x.split()) for x in lines], paras=paras,
                      pauses=[0] * nparas, lines=lines))
    _t = [x for x in SEC[ci] if x[0] in ("card", "map")]
    CH.append((_t[-1][1][:60], ci, 1))

if __name__ == "__main__":
    print("sections", len(TEXTS), "paras", sum(len(t["paras"]) for t in TEXTS),
          "words", sum(sum(t["words"]) for t in TEXTS))
    for i, t in enumerate(TEXTS, 1):
        assert len(t["words"]) == len(t["paras"]), (i, len(t["words"]), len(t["paras"]))
        assert len(t["mp3"]) == len(t["paras"])
    print("chapters", len(CH))
    print("clips", TEXTS[0]["mp3"][:3], TEXTS[13]["mp3"])
    for i, t in enumerate(TEXTS, 1):
        for sp in t["paras"]:
            if sp[0] == "code":
                fn, (a, b) = sp[1], sp[2]
                n = len(open(f"{DIR}/assets/{fn}", encoding="utf-8").read().split("\n"))
                assert b <= n, (fn, a, b, n)
    print("code slices ok")
