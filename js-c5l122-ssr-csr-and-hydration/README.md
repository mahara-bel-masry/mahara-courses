# SSR و CSR وتهييدريشن

دبلومة Advanced JavaScript — الدرس 122، كورس 5.

## إيه اللي بيتشغّل

`dom122.cjs` شيم بسيط للدوم (عُقد، أولاد، عدد هاندلرز)، و`tasks.json` فيه بيانات الدرس. التجارب بتغطي الـ SSR، والـ CSR، والتهييدريشن، وعدم التطابق (mismatch)، والتقرير.

## التشغيل

من جوه الفولدر، كل تجربة لوحدها:

```bash
node ex_ssr.cjs
```

`runfinal.sh` جوّه الفولدر بيفترض مسار البناء الأصلي؛ لتشغيل الكل من غير السكريبت شغّل `node ex_*.cjs` واحد ورا التاني.

## الملفات

- `dom122.cjs`
- `ex_csr.cjs`
- `ex_hydrate.cjs`
- `ex_mismatch.cjs`
- `ex_report.cjs`
- `ex_ssr.cjs`
- `runfinal.sh`
- `tasks.json`
