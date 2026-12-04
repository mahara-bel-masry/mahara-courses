# درس 1.6: الفرق بين batch وstreaming

مسار هندسة البيانات من الصفر | مهارة بالمصري | الكورس 1

نفس تلات تلاف حدث مخترع بنحسبه بالـ batch وبالـ streaming وبالـ micro-batch ونقارن (الجزء 1)، والأحداث المتأخرة وإعادة التشغيل وشرح Kafka بالكلام بس (الجزء 2).

## الفيديو
- الجزء 1: https://youtu.be/ABqC6I9fFow
- الجزء 2: https://youtu.be/xBCdADw1nqk

## الملفات
- `de-c1l6-learner.pdf`: الملخص التعليمي للدرس
- `code/`: الكود والبيانات وسجلات التشغيل (script وdata وrun وdocs)

## تشغيل الكود
Python 3.13، من جوه مجلد `code/`. export PYTHONPATH=script ثم python script/make_events.py وbatch_report.py وstream_sim.py (الترتيب الكامل في code/README.md). مفيش حزم تانية مطلوبة.

كل ملف `.out` في `code/run/` هو ناتج التشغيل الفعلي في الفيديو. الأحداث مؤلفة بكود لشركة وهمية (نايل باسكت).
