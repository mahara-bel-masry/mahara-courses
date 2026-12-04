# درس 1.4: الفرق العملي بين ETL وELT بكود شغال

مسار هندسة البيانات من الصفر | مهارة بالمصري | الكورس 1

نفس القواعد على نفس الملف بالطريقتين: ETL في بايثون وELT في DuckDB بـ SQL، والمقارنة صف بصف (الجزء 1)، والغلطة المتأخرة والمعمل (الجزء 2).

## الفيديو
- الجزء 1: https://youtu.be/NDLq8w03-_0
- الجزء 2: https://youtu.be/_hJQthLrc48

## الملفات
- `de-c1l4-learner.pdf`: الملخص التعليمي للدرس
- `code/`: الكود والبيانات وسجلات التشغيل (script وdata وrun)

## تشغيل الكود
Python 3.13، من جوه مجلد `code/`. pip install duckdb==1.5.6 ثم export PYTHONPATH=script وpython script/etl.py وelt.py وcompare.py (الترتيب الكامل في code/README.md)

كل ملف `.out` في `code/run/` هو ناتج التشغيل الفعلي في الفيديو. البيانات مؤلفة بكود لشركة وهمية (نايل باسكت).
