# الدرس 92 — الجزء الأول: اختبار المكوّنات بـ Testing Library و jsdom

كود الجزء الأول من الدرس. الاعتماديات بتتجاب بـ `npm install` (jsdom و@testing-library/dom و@testing-library/user-event) — فولدر `vendor/` مش مرفوع على الريبو.

## التشغيل

```sh
./regen.sh                        # 4 تجارب + سطر التقرير، وبيكتب النواتج والبصمات
sha256sum -c sha256sums.txt       # لازم يطلع OK، والملفات زي ما هي
```

## الملفات

| الملف | بيعمل إيه |
|---|---|
| `component.cjs` | المكوّن اللي بنختبره: منطقة search، خانة searchbox بـaria-label، زرار، منطقة status، ستة نتايج، ورسالة alert |
| `search-fake.cjs` | دالة بحث مزيّفة بتقرا من `proj/results.json` وبتسجّل النداءات |
| `ex_queries.cjs` | الاستعلام بالدور والاسم مقابل استعلام هش |
| `ex_events.cjs` | الكتابة والضغط بـuser-event |
| `ex_async.cjs` | الحالة غير المتزامنة: pending ثم settled |
| `ex_errors.cjs` | إدخال فاضي، ورد فيه مشكلة |
| `ex_report.cjs` | بيجمع الأربع تجارب في `proj/report.json` |
| `proj/results.json` | بيانات النتايج الثابتة |
| `proj/report.json` | التقرير المتولّد من التشغيل |

## النواتج المتوقعة

```
ex_queries: role_hits = 6 · labelled_input = 1 · brittle_selector_hits = 0 · role_query_failures = 0
ex_events:  typed_chars = 3 · search_calls = 1 · rendered_items = 3 · status_text = لقينا 3 نتائج
ex_async:   pending_seen = 1 · pending_after = 0 · settled = 1 · rendered_items = 3
ex_errors:  alerts_after_empty = 1 · calls_after_empty = 0 · alerts_total = 2 · search_calls = 1 · items_after_error = 0
ex_report:  experiments = 4 · checks = 17 · failures = 0 · rendered_items_total = 6
```

الأرقام دي مطبوعة من التشغيل نفسه، مش مكتوبة في الكود. بيئة التشغيل في `runs.log`، والبصمات في `sha256sums.txt`.

الجزء التاني من الدرس في `../part2/`.
