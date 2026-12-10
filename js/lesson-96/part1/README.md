# الدرس 96 — الجزء الأول: Debugging في Node

كود الجزء الأول: مشروع محلي من ستة ملفات في `proj/`، وخمس تجارب على inspector جوّا node نفسه. مفيش browser ومفيش مكتبات خارجية ومفيش شبكة.

## التشغيل

```sh
cd final_runs
./regen.sh                        # بيشغل الخمس تجارب مرتين لكل واحدة ويقارن
sha256sum -c sha256sums.txt       # لازم يطلع SHAOK
```

## الملفات

| الملف | بيعمل إيه |
|---|---|
| `proj/server.js` | server محلي بيرد على `/sum` و`/ratio` وفحص الحالة، وبيرجع 200 أو 500 |
| `proj/handler.js` | دوال الجمع والقسمة والتوجيه |
| `proj/data.json` | تلات elements (التالت ناقص value)، والمقام صفر |
| `proj/expected.json` | القيم المتوقعة (total=35، ratio=5) |
| `proj/config.js` | العنوان المحلي ومنافذ server والتصحيح |
| `proj/cdp.js` | فتح node بالـinspector والاتصال بيه |
| `final_runs/ex_attach.cjs` | الاتصال وقراية نسخة التشغيل وعدد السكربتات |
| `final_runs/ex_break.cjs` | breakpoint على سطر الجمع وقراية frame والمتغير |
| `final_runs/ex_watch.cjs` | متابعة قيمة على تلات وقفات |
| `final_runs/ex_exception.cjs` | الوقوف على exception وقراية نوعه |
| `final_runs/ex_report.cjs` | ورقة واحدة من ملفات الناتج الأربعة |

## النواتج المتوقعة

```
ex_attach:    node_version=v22.23.5 · scripts_seen=121 · paused 8 سطور
ex_break:     paused_line=6 · call_frames=6 · hit_breakpoints=1 · status=200 · body_total_is_null=yes
ex_watch:     watch_reads=3 · 0 → 10 → 30 · items_missing_value=1
ex_exception: exception_class=RangeError · exception_text=RangeError: divisor is zero · status=500
ex_report:    report_files=4 · report_lines=36 · break_line=6 · watch_third=30
```

بيئة التشغيل في `final_runs/runs.log`، والبصمات في `final_runs/sha256sums.txt`.

الجزء التاني من الدرس في `../part2/`.
