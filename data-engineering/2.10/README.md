# 2.10 — الاختبارات واللوجينج في Python (الجزء 1 من 2)

`script/t01..t17`: سكربتات اللاب بالترتيب — من «العين مش تست» لحد ملخص بيتقارن بالبيانات المتوقعة.
`script/pipeline.py` و`script/errors.py`: الكود اللي التست واللوج بيشتغلوا عليه (تنضيف الصفوف وترميز الأخطاء).
`script/make_data.py`: بيولّد `data/orders.csv` (1200 صف) بغلطات معدودة، و`data/expected.json` بالأرقام المتوقعة.
`data/wrong_header.csv`: ملف بترويسة غلط، لخطوة فحص الترويسة.

**التشغيل:** من جوه الفولدر، بالترتيب:
```
python3 script/make_data.py
python3 script/t01_why_test.py    # وكل سكربت بعده بنفس الطريقة لحد t17_summary.py
```
مكتبة Python القياسية بس (`unittest`، مفيش pytest). مفيش إنترنت.
