import glob, os

TAG = "l86p2"
DIR = "/downloads/l86p2/build"
L = "الكورس 4 - الدرس 10"
H = "Mutation testing - الجزء 2 من 2"
VOICE = "/downloads/l86p2/build/voice/all86"
EXT = "wav"
SCR = "/downloads/l86p2/build/script"

FOOTS = {"default": "المشروع نسخة تجريبية على القرص، وكل ناتج من تشغيلة حقيقية محفوظة"}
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
#   ("map",  title, items)        lesson map
#   ("code", file, (a, b), cap)   code window + output slice
SEC = {
    1: [("map", "الجزء التاني: من السكور الخام للتقرير الكامل",
         ["تقرير mutation بيتكتب على القرص",
          "قراءة فرز تبدأ بالعايشين",
          "توزيع العمليات في الكاتالوج",
          "علامة المكافئ بسبب مكتوب",
          "تشغيل تزايدي على المتغير بس",
          "بوابة سكور في خط التسليم",
          "أربع غلطات متقاسة"])],
    2: [("code", "mr_build.cjs", (1, 12), "نسخة مؤقتة، الكاتالوج كله عليها، وبعدين التقرير"),
        ("card", "تقرير الميوتيشن: ملف على القرص",
         ["ملف نصي جوه نسخة العمل، مش لوحة ويب",
          "قسم لكل ملف مصدر وسطر لكل ميوتنت",
          "المصير: مقتول أو عايش أو مكافئ أو خطأ",
          "الناتج: تمانية مقتولين وأربعة عايشين وصفر أخطاء",
          "الخام سبعة وستين، والعادل تلاتة وسبعين",
          "كل ميوتنت اتقاس على نسخة نضيفة"])],
    3: [("code", "mr_read.cjs", (1, 14), "بيعيد بناء التقرير وبيقراه وبيطلّع أسطر الفرز"),
        ("card", "قراءة التقرير قراءة فرز",
         ["العايشين الأول لأن كل واحد محتاج قرار",
          "بعدهم المكافئ اللي اتحط على جنب",
          "المقتولين في الآخر لأنهم مطمنين",
          "تلاتة محتاجين قرار على مشروع الدرس",
          "الفرز على ملف مكتوب مش على الشاشة"])],
    4: [("code", "mr_ops.cjs", (1, 15), "بيعد العمليات من الكاتالوج من غير ما يشغّل تست واحد"),
        ("card", "خمس عمليات في الكاتالوج",
         ["حدود: خمسة ميوتنتس",
          "ثوابت: اتنين",
          "حساب: اتنين",
          "تقريب: واحدة",
          "حذف: اتنين",
          "التوزيع بيقولك الكاتالوج بيقيس إيه"])],
    5: [("code", "dm_mark.cjs", (1, 14), "بيشغّل الكاتالوج ويكتب ملف الاستبعاد بالسبب"),
        ("card", "علامة المكافئ بسبب مكتوب",
         ["المكافئ بيغيّر النص من غير ما يغيّر السلوك",
          "مفيش تست يقتله، فحسابه في السكور ظلم",
          "العلامة بتحرّك السكور من غير ما تلمس الجناح",
          "العلامة من غير سبب بتبان زي التهرب",
          "السبب بيثبت إن حد بص على التعديل"])],
    6: [("code", "dm_delta.cjs", (1, 13), "بياخد قايمة المتغير ويشغّل ميوتنتس الملفات دي بس"),
        ("card", "التشغيل التزايدي على المتغير بس",
         ["الكامل بيجرب كل ميوتنت على كل ملف",
          "التزايدي بياخد قايمة المتغير بس",
          "عشرة اتشغّلوا واتنين اتخطّوا على مشروع الدرس",
          "القايمة من أداة النسخ مش من الذاكرة",
          "التزايدي للرد السريع، والكامل قبل التسليم"])],
    7: [("code", "mt_gate.cjs", (1, 18), "بوابة بتفشل البناء لما السكور العادل ينزل"),
        ("card", "بوابة السكور في خط التسليم",
         ["بتقرا السكور العادل بس",
          "فشل عند تلاتة وسبعين، ونجاح عند مية",
          "الحد قرار فريق مش رقم مقدس",
          "بتحرس اللي بيتقاس بس",
          "لما تفشل، القراءة تروح للتقرير"])],
    8: [("card", "سيناريو فريق: أربع تحديّات",
         ["تقرير بيتقري من أول سطر لآخره",
          "علامة مكافئ من غير سبب",
          "قايمة متغير مكتوبة بالإيد",
          "بوابة على السكور الخام",
          "النهاية: نظام هادي بأربع عادات"])],
    9: [("card", "أربع غلطات متقاسة في الجزء ده",
         ["بوابة قرت الخام بدل العادل",
          "تقرير اتقري من كاش قديم",
          "علامة مكافئ على حدس",
          "تزايدي بقايمة ملفات قديمة",
          "كل غلطة بتطلع رقم شكله مريح"])],
    10: [("card", "تطبيق: ابني التقرير واقراه",
          ["mr_build: التقرير على نسخة مؤقتة",
           "mr_read: أسطر الفرز",
           "mr_ops: توزيع العمليات",
           "الأصل ما اتلمسش",
           "اقرا report_mut.md بعينك"])],
    11: [("card", "تطبيق: العلامة والتزايدي والبوابة",
          ["dm_mark: السكور العادل اتحرك",
           "dm_delta: المتغير بس اللي اشتغل",
           "mt_gate: فشل ونجاح",
           "الأربع غلطات واحد واحد",
           "runs.log فيه سطر لكل سكربت"])],
    12: [("card", "ملخص الجزء التاني",
          ["التقرير: ملف على القرص",
           "الفرز: العايشين الأول",
           "الكاتالوج: خمس عمليات",
           "العلامة: سبب مكتوب",
           "التزايدي: قايمة من أداة النسخ",
           "البوابة: العادل بس"])],
    13: [("card", "أسئلة الفهم",
          ["خام مقابل عادل",
           "ليه الفرز يبدأ بالعايشين",
           "شرط علامة المكافئ",
           "إيه اللي بيحمي التزايدي",
           "ليه البوابة بتقرا العادل",
           "ليه التقرير على القرص"])],
    14: [("card", "الختام والجسر للدرس الجاي",
          ["تقرير وفرز وعلامة وبوابة",
           "الدرس الجاي: اختبار الـ DOM",
           "اشترك في القناة"])],
}

PART_OF = [1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4, 5, 5, 5]

# display-only wrapping for source lines wider than the code card can show.
# The file on disk is NOT changed; every character is kept, only line breaks added.
WRAP = {
    "dm_mark.cjs": {
        10: ["fs.writeFileSync(",
             "  path.join(dir, 'exclusions.json'),",
             "  JSON.stringify([{ id: 'm8', reason: 'same behavior for integer quantities' }], null, 2) + '\\n');"],
    },
}


def wrap_disp(fn, a, b):
    """Return (display text, per-display-line source line labels) or None."""
    if fn not in WRAP:
        return None
    src = open(f"{DIR}/assets/{fn}", encoding="utf-8").read().split("\n")
    out, labels = [], []
    for ln in range(a, b + 1):
        if ln in WRAP[fn]:
            for k, part in enumerate(WRAP[fn][ln]):
                out.append(part)
                labels.append(str(ln) if k == 0 else "")
        else:
            out.append(src[ln - 1])
            labels.append(str(ln))
    return "\n".join(out) + "\n", labels


TEXTS = []
CH = []
counters = {}
files = sorted(glob.glob(f"{SCR}/s[0-9][0-9].txt"))
assert len(files) == 14, len(files)
for ci, f in enumerate(files, 1):
    lines = [x for x in open(f, encoding="utf-8").read().split("\n") if x.strip()]
    nparas = len(lines)
    part = PART_OF[ci - 1]
    # one clip per paragraph, cut from the delivered part audio by split_audio.py
    clips = [f"s{ci:02d}_{i + 1:02d}.{EXT}" for i in range(nparas)]
    specs = SEC[ci]
    paras = []
    for i, line in enumerate(lines):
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
            wd = wrap_disp(fn, a, b)
            if wd:
                disp, labels = wd
                nn = len(disp.split("\n")) - 1
                act = [i % nn]
                paras.append(("code", fn, (a, b), nn, act, cap,
                              out_slice(fn, a, b, i, nparas), disp, labels))
            else:
                nn = b - a + 1
                act = [i % nn]
                paras.append(("code", fn, (a, b), nn, act, cap, out_slice(fn, a, b, i, nparas)))
    TEXTS.append(dict(mp3=clips, words=[len(x.split()) for x in lines], paras=paras, pauses=[0] * nparas))
    _t = [x for x in SEC[ci] if x[0] in ("card", "map")]
    _title = _t[-1][1] if _t else open(f, encoding="utf-8").read().split("\n")[0][:60]
    CH.append((_title[:60], ci, 1))

if __name__ == "__main__":
    print("sections", len(TEXTS), "paras", sum(len(t["paras"]) for t in TEXTS),
          "words", sum(sum(t["words"]) for t in TEXTS))
    for i, t in enumerate(TEXTS, 1):
        assert len(t["words"]) == len(t["paras"]), (i, len(t["words"]), len(t["paras"]))
        assert len(t["mp3"]) == len(t["paras"]), (i, len(t["mp3"]))
    print("chapters", len(CH))
    print("clips sample", TEXTS[0]["mp3"][:3], TEXTS[1]["mp3"][:3], TEXTS[13]["mp3"])
    for i, t in enumerate(TEXTS, 1):
        for sp in t["paras"]:
            if sp[0] == "code":
                fn, (a, b) = sp[1], sp[2]
                n = len(open(f"{DIR}/assets/{fn}", encoding="utf-8").read().split("\n"))
                assert b <= n, (fn, a, b, n)
    print("code slices ok")
