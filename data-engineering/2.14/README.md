# 2.14 — lab: reshape و merge

p01..p20 سكربتات اللاب بالترتيب، وكل سكربت جنبه ملف `.out` بنفس الاسم فيه مخرج التشغيل اللي بيتعرض على الشاشة.
`common.py` و `clean_lib.py`: أدوات مشتركة للتحميل والتنظيف.
`data/`: بيانات اللاب — `make_data.py` بيولّد `orders.csv` و`expected.json` بغلطات معروفة ومعدودة (seed ثابت)، و`lookup_cities*.csv` جداول بحث، و`shop.db` قاعدة SQLite.
`de214a-lesson.pdf` و `de214b-lesson.pdf`: ملاحظات الجزأين كاملة (نفس اللاب بيخدم الجزأين).

**التشغيل:** من جوه الفولدر، بالترتيب:
```
python3 data/make_data.py
PYTHONPATH=. python3 p01_versions.py     # وكل سكربت بعده بنفس الطريقة
```
محتاج Python 3.10+ و pandas. مفيش إنترنت.
