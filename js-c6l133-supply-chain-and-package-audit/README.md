# سلسلة التوريد وتقييم الحزم قبل التركيب

دبلومة Advanced JavaScript — الدرس 133، كورس 6.

## إيه اللي بيتشغّل

`check.cjs` و`audit.cjs` و`decide.cjs` بيقروا `lock.json` و`audit.json` و`pkg.json` و`provenance.json` ويطلعوا قرار حسب `policy.json`. التجارب بتغطي الفحص، والتدقيق، والقرار، والـprovenance، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_check.cjs
```

## الملفات

- `audit.json`
- `auditmod.cjs`
- `check.cjs`
- `decide.cjs`
- `ex_audit.cjs`
- `ex_check.cjs`
- `ex_decide.cjs`
- `ex_prov.cjs`
- `ex_report.cjs`
- `lock.json`
- `pkg.json`
- `policy.json`
- `provenance.json`
- `provmod.cjs`
- `runfinal.sh`
