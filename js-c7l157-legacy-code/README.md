# الكود الموروث: Legacy code

دبلومة Advanced JavaScript — الدرس 157، كورس 7.

## إيه اللي بيتشغّل

`legacy.cjs` هو الكود القديم (`var` و`==` ولوب `for` عادية) وفيه `total` و`findById` و`formatName`.
`tests.cjs` تستات بتثبّت سلوكه الحالي قبل أي تعديل.
`edited.cjs` هو التعديل: بيضيف `totalQty` وبيعيد تصدير القديم زي ما هو.
والتجارب بتشغّل التستات على القديم، وتقارن قبل وبعد، وتطلع الفرق.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_safe.cjs
```

## الملفات

- `legacy.cjs`
- `edited.cjs`
- `tests.cjs`
- `ex_legacy.cjs`
- `ex_safe.cjs`
- `ex_suite.cjs`
- `runfinal.sh`
