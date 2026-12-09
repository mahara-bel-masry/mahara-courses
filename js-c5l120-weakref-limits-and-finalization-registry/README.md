# حدود المرجع الضعيف والتسجيل

دبلومة Advanced JavaScript — الدرس 120، كورس 5.

## إيه اللي بيتشغّل

`heap120.cjs` بيبني الأوبجكتس من `recording.json`. التجارب بتغطي المرجع الضعيف (WeakRef)، والـ FinalizationRegistry، وحدود التنضيف، والتقرير. الـrunfinal.sh بيشغّل التجارب بـ`node --expose-gc`.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node --expose-gc ex_weak.cjs
```

## الملفات

- `ex_limit.cjs`
- `ex_registry.cjs`
- `ex_report.cjs`
- `ex_weak.cjs`
- `heap120.cjs`
- `recording.json`
- `runfinal.sh`
