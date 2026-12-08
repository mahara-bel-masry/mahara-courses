# de31a - lab

assets/  خطوات اللاب (run_all.sh بيشغلهم كلهم)
script/  سكربت الدرس وأدوات الفحص
logs/    18 لوج خطوة، وهي نفسها اللي كروت اللوج على الشاشة مأخوذة منها بالحرف
durs_actual.json  مدد الكروت الفعلية من الرندر
de31a-lesson.pdf  ملاحظات الدرس كاملة

التشغيل: cd assets && bash run_all.sh (بيحتاج python 3.10+ و sqlite3 و duckdb و pandas).
البيانات مولّدة محلياً (seed.py)، ومفيش إنترنت مطلوب.
