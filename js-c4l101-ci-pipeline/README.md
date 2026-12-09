# بناء الـ CI Pipeline: المراحل والشروط والـ Matrix والكاش والـ Artifacts

دبلومة Advanced JavaScript — الدرس 101، كورس 4.

## إيه اللي بيتشغّل

`runner.cjs` بيقرا `pipeline.json` وينفّذ المراحل بالترتيب وبالشروط. التجارب بتغطي خطة المراحل، التشغيل الناجح، التخطي، الفشل، الـ matrix، الكاش، الـ artifacts، والتقرير النهائي.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_plan.cjs
```

## الملفات

- `ex_artifacts.cjs`
- `ex_cache.cjs`
- `ex_fail.cjs`
- `ex_matrix.cjs`
- `ex_plan.cjs`
- `ex_report.cjs`
- `ex_run_ok.cjs`
- `ex_skip.cjs`
- `pipeline.json`
- `runfinal.sh`
- `runner.cjs`
