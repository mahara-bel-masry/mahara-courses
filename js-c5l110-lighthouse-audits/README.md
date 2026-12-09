# تدقيق Lighthouse: الفرص والأولويات

دبلومة Advanced JavaScript — الدرس 110، كورس 5.

## إيه اللي بيتشغّل

`lh.cjs` بيقرا تقريرين لـ Lighthouse من `reports/` (قبل وبعد) ويستخرج التدقيقات اللي وقعت والفرص اللي فيها توفير. التجارب بتغطي التدقيقات والفرص والأولويات والمقارنة بين قبل وبعد والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_audits.cjs
```

runfinal.sh جوّه الفولدر بيفترض مسار البناء الأصلي؛ لتشغيل تجربة لوحدها استخدم `node ex_*.cjs` من جوه الفولدر.

## الملفات

- `ex_audits.cjs`
- `ex_compare.cjs`
- `ex_opportunities.cjs`
- `ex_priorities.cjs`
- `ex_report.cjs`
- `lh.cjs`
- `runfinal.sh`
- `reports/after.json`
- `reports/before.json`
