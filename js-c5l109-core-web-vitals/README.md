# الـ Core Web Vitals: LCP وCLS وINP

دبلومة Advanced JavaScript — الدرس 109، كورس 5.

## إيه اللي بيتشغّل

`vitals.cjs` بيقرا `events.json` ويحسب LCP وCLS وINP ويطلع حكم كل واحد، و`page/` هي الصفحة المقاسة. التجارب بتغطي LCP وCLS وINP والمقاييس والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_lcp.cjs
```

runfinal.sh جوّه الفولدر بيفترض مسار البناء الأصلي؛ لتشغيل تجربة لوحدها استخدم `node ex_*.cjs` من جوه الفولدر.

## الملفات

- `events.json`
- `ex_cls.cjs`
- `ex_inp.cjs`
- `ex_lcp.cjs`
- `ex_report.cjs`
- `ex_vitals.cjs`
- `runfinal.sh`
- `vitals.cjs`
- `page/app.css`
- `page/app.js`
- `page/index.html`
