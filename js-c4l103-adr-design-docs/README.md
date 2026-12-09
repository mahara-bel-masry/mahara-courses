# الـ ADR والـ Design Docs: توثيق القرارات المعمارية

دبلومة Advanced JavaScript — الدرس 103، كورس 4.

## إيه اللي بيتشغّل

`adr.cjs` بيحلّل الـ ADR ويتحقق من أقسامه، و`designdoc.cjs` بيبني مستند التصميم، و`statuses.cjs` فيه حالات الـ ADR المسموحة، و`indexer.cjs` بيعمل فهرس. التجارب بتغطي التحليل والتحقق والحالات والفهرس وفحص المستندات والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_adr_parse.cjs
```

## الملفات

- `adr.cjs`
- `designdoc.cjs`
- `ex_adr_parse.cjs`
- `ex_adr_validate.cjs`
- `ex_doc_lint.cjs`
- `ex_index.cjs`
- `ex_report.cjs`
- `ex_status.cjs`
- `indexer.cjs`
- `runfinal.sh`
- `statuses.cjs`
