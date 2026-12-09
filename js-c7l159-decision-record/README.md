# وثيقة قرار فيها بديل وتكلفة

دبلومة Advanced JavaScript — الدرس 159، كورس 7.

## إيه اللي بيتشغّل

`decision.md` هي وثيقة القرار: بديلين، وتكلفة كل واحد، والمعايير، والقرار النهائي.
`original.cjs` الكود الأصلي، و`optA.cjs` و`optB.cjs` البديلين، و`tests.cjs` تسع تستات بتثبّت السلوك.
`ex_decision.cjs` بيقرا الوثيقة ويعدّ البدائل والتكاليف ويطلع المرفوض.
`ex_cost.cjs` بيطبّق المعايير على البديلين ويطلع البديل المختار.
`ex_compare.cjs` بيقارن البديلين سطر بسطر ويطلع الفرق بينهم.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_cost.cjs
```

## الملفات

- `decision.md`
- `original.cjs`
- `optA.cjs`
- `optB.cjs`
- `tests.cjs`
- `ex_decision.cjs`
- `ex_cost.cjs`
- `ex_compare.cjs`
- `runfinal.sh`
