# الـ Critical Rendering Path: المسار الحرج للرندر

دبلومة Advanced JavaScript — الدرس 108، كورس 5.

## إيه اللي بيتشغّل

`crp.cjs` بيقرا صفحة `page/` ويستخرج سلسلة الموارد اللي بتحجب الرندر ويقيس تكلفة الـ parse لكل واحد. التجارب بتغطي المراحل، وتكلفة الـ parse، والـ defer، وعنق الزجاجة، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
node ex_stages.cjs
```

أو تجربة لوحدها:

```bash
node ex_bottleneck.cjs
```

## الملفات

- `crp.cjs`
- `ex_bottleneck.cjs`
- `ex_defer.cjs`
- `ex_parse.cjs`
- `ex_report.cjs`
- `ex_stages.cjs`
- `page/app.css`
- `page/app.js`
- `page/base.css`
- `page/extra.js`
- `page/index.html`
- `page/vendor.js`
