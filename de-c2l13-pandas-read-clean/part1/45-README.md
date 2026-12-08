# de213a - lab (الجزء 1 من 2)

assets/  خطوات اللاب (run_all.sh بيشغلهم كلهم)
logs/    20 لوج خطوة، وهي نفسها اللي كروت اللوج على الشاشة مأخوذة منها بالحرف
data/    بيانات اللاب (orders.csv و shop.db و make_data.py و expected.json)
lesson-213-part1.pdf  ملاحظات الدرس كاملة

التشغيل: cd assets && bash run_all.sh (بيحتاج python 3.10+ و sqlite3 و duckdb و pandas).
البيانات مولّدة محلياً (make_data.py / seed.py)، ومفيش إنترنت مطلوب.
