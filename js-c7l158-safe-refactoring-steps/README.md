# التقسيم بخطوات آمنة: سلسلة تغييرات مقيسة

دبلومة Advanced JavaScript — الدرس 158، كورس 7.

## إيه اللي بيتشغّل

`original.cjs` نقطة البداية، و`step1..step4` أربع خطوات صغيرة، كل خطوة بتعيد تصدير نفس الـAPI وبتغيّر حاجة واحدة بس.
`tests.cjs` تسع تستات بتثبّت السلوك قبل أي تغيير.
`ex_steps.cjs` بيشغّل التستات على الأصل وعلى كل خطوة.
`ex_series.cjs` بيعدّ السلسلة: كام خطوة، وكام رجوع، وكام حاجة اتضافت للـAPI وكام فضلت زي ما هي.
`ex_guard.cjs` بيقارن قبل وبعد: نفس التستات، ونفس الإجمالي، ونفس شكل التسمية.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_steps.cjs
```

## الملفات

- `ex_steps.cjs`
- `ex_series.cjs`
- `ex_guard.cjs`
- `original.cjs`
- `step1.cjs`
- `step2.cjs`
- `step3.cjs`
- `step4.cjs`
- `tests.cjs`
- `runfinal.sh`
