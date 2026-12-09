# هجمات السكريبت في الواجهة (XSS: الأنواع والدفاع)

دبلومة Advanced JavaScript — الدرس 129، كورس 6.

## إيه اللي بيتشغّل

`defense.cjs` فيه الدفاع مقابل الحمولات في `payloads.json`، و`contexts.json` فيها السياقات. التجارب بتغطي السياقات، والـescape، والهجوم، والفحص، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_contexts.cjs
```

## الملفات

- `cases.json`
- `contexts.json`
- `defense.cjs`
- `ex_attack.cjs`
- `ex_check.cjs`
- `ex_contexts.cjs`
- `ex_escape.cjs`
- `ex_report.cjs`
- `payloads.json`
- `runfinal.sh`
- `tasks.json`
