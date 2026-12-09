# قبل وبعد: قياس فرق الأداء وتوثيقه

دبلومة Advanced JavaScript — الدرس 113، كورس 5.

## إيه اللي بيتشغّل

`recording.json` فيه قياس قبل التعديل وقياس بعده، و`prof.cjs` بيلخّص الاتنين. التجارب بتغطي حالة قبل، وحالة بعد، والفرق بينهم، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_delta.cjs
```

runfinal.sh جوّه الفولدر بيفترض مسار البناء الأصلي؛ لتشغيل تجربة لوحدها استخدم `node ex_*.cjs` من جوه الفولدر.

## الملفات

- `ex_after.cjs`
- `ex_before.cjs`
- `ex_delta.cjs`
- `ex_report.cjs`
- `prof.cjs`
- `recording.json`
- `runfinal.sh`
