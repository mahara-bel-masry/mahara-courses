# Critical rendering path

دبلومة Advanced JavaScript — الدرس 108، كورس 5.

## إيه اللي بيتشغّل

`crp.cjs` بيقرا صفحة `page/` ويستخرج سلسلة الموارد اللي بتحجب الرندر ويقيس تكلفة الـ parse لكل واحد. التجارب بتغطي المراحل، وتكلفة الـ parse، والـ defer، وعنق الزجاجة، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_stages.cjs
```

## الملفات

- `crp.cjs`
- `ex_bottleneck.cjs`
- `ex_defer.cjs`
- `ex_parse.cjs`
- `ex_report.cjs`
- `ex_stages.cjs`
- `runfinal.sh`
