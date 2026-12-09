# قراية التنبيهات والقرار بعدها

دبلومة Advanced JavaScript — الدرس 140، كورس 6.

## إيه اللي بيتشغّل

`parse.cjs` بيقرا التنبيهات من `advisories.json` والحزم المثبتة من `installed.json`، و`decide.cjs` بيطلع القرار من `fields.json`. التجارب بتغطي التنبيهات، والقرار، والحقول، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_advisories.cjs
```

## الملفات

- `advisories.json`
- `decide.cjs`
- `ex_advisories.cjs`
- `ex_decide.cjs`
- `ex_fields.cjs`
- `ex_report.cjs`
- `fields.json`
- `installed.json`
- `parse.cjs`
- `runfinal.sh`
