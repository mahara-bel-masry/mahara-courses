# الكاش: HTTP وCDN وService Worker

دبلومة Advanced JavaScript — الدرس 114، كورس 5.

## إيه اللي بيتشغّل

`recording.json` فيه الأصول وكل واحد قابل للكاش ولا لأ، و`cache.cjs` بيلخّص القابل والغير قابل. التجارب بتغطي حالة قبل، وحالة بعد، والـ Service Worker، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_sw.cjs
```

runfinal.sh جوّه الفولدر بيفترض مسار البناء الأصلي؛ لتشغيل تجربة لوحدها استخدم `node ex_*.cjs` من جوه الفولدر.

## الملفات

- `cache.cjs`
- `ex_after.cjs`
- `ex_before.cjs`
- `ex_report.cjs`
- `ex_sw.cjs`
- `recording.json`
- `runfinal.sh`
