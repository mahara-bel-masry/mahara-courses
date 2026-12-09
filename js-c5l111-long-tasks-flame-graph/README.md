# الـ Long Tasks والـ Flame Graph: فين الوقت بيضيع

دبلومة Advanced JavaScript — الدرس 111، كورس 5.

## إيه اللي بيتشغّل

`prof.cjs` بيقرا `recording.json` ويستخرج المهام الطويلة والوقت الحاجب وشجرة الاستدعاء. التجارب بتغطي المهام، والـ flame graph، والمهام اللي عدّت الحد، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_tasks.cjs
```

runfinal.sh جوّه الفولدر بيفترض مسار البناء الأصلي؛ لتشغيل تجربة لوحدها استخدم `node ex_*.cjs` من جوه الفولدر.

## الملفات

- `ex_flame.cjs`
- `ex_long.cjs`
- `ex_report.cjs`
- `ex_tasks.cjs`
- `prof.cjs`
- `recording.json`
- `runfinal.sh`
