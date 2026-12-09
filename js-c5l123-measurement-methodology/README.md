# منهجية القياس

دبلومة Advanced JavaScript — الدرس 123، كورس 5.

## إيه اللي بيتشغّل

`bench123.cjs` فيه بيانات ثابتة وأدوات القياس (المتوسط، الوسيط، الانتشار، وإزالة الشواذ)، و`tasks.json` فيه بيانات الدرس. التجارب بتغطي الضجيج، والـ warmup، والوسيط، والشواذ، والتقرير.

## التشغيل

من جوه الفولدر، كل تجربة لوحدها:

```bash
node ex_noisy.cjs
```

`runfinal.sh` جوّه الفولدر بيفترض مسار البناء الأصلي؛ لتشغيل الكل من غير السكريبت شغّل `node ex_*.cjs` واحد ورا التاني.

## الملفات

- `bench123.cjs`
- `ex_median.cjs`
- `ex_noisy.cjs`
- `ex_outlier.cjs`
- `ex_report.cjs`
- `ex_warmup.cjs`
- `runfinal.sh`
- `tasks.json`
