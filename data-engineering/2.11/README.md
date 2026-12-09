# 2.11 — الموديولات والحزم وبيئة العمل في Python (الجزء 2 من 2)

`script/make_data.py`: بيولّد `data/orders.csv` (900 صف) بغلطات معدودة، و`data/expected.json` بالأرقام المتوقعة.
`script/make_project.py`: بيبني شجرة المشروع كاملة تحت `proj/` — حزمة `pipeline` (reader / checks / report / config)، وديمو الاستيراد، واستيراد دائري متعمد في `broken/`، وتستات.
`script/common_line.py`: سطر بيطبع نسخة Python.

**التشغيل:** من جوه الفولدر:
```
python3 script/make_data.py
python3 script/make_project.py
mkdir -p proj/data && cp data/orders.csv data/expected.json proj/data/
cd proj && python3 demo_import.py          # وكل ديمو بعده بنفس الطريقة
cd proj && python3 -m pipeline             # تشغيل كامل: rows 900 | clean 803 | rejected 97
cd proj && python3 -m unittest discover -s tests -v
cd proj && python3 demo_report.py          # يقارن النتيجة بالأرقام المتوقعة
```
مكتبة Python القياسية بس. مفيش إنترنت. خطوات الـvenv في الدرس بتتعمل على جهازك، مش هنا.
