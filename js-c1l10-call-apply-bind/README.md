# الدرس العاشر: call وapply وbind

الكورس الأول من دبلومة الجافاسكريبت المتقدمة (Advanced JavaScript)، الجزء 12 في السلسلة.

## الفيديوهات
- الجزء الأول (26:09): https://youtu.be/HumOxofyGyY
- الجزء التاني (27:08): https://youtu.be/SX68imz9PnE

## ملخص
الدرس بيشرح إزاي this بتضيع لما الدالة تتفصل عن الكائن، وإزاي call وapply بينفذوا الدالة فورًا بـthis من عندك والفرق بينهم في شكل المعاملات، وإزاي bind بترجع دالة جديدة this فيها مثبتة، وتثبيت المعاملات (partial application)، وbind مع new، واستعارة method، وإصلاح callback فقد this، وليه bind جوه listener بتمنع الحذف، ونسخة بسيطة من bind، وخطوات قراءة this في أي كود، وتمارين وأسئلة.

## محتوى الفولدر
- `chapters-part1.txt` و `chapters-part2.txt`: فصول الفيديوين بالثواني والوقت والعنوان.
- `description-p1.txt` و `description-p2.txt`: وصف الفيديوين.
- `code/`: ملفات الأمثلة (16 ملف `.cjs` وملف `.out` بنفس الاسم لكل واحد)، و`run_log.txt` فيه التشغيل الحقيقي، و`HOW-TO-RUN.txt`.

## ترتيب الملفات في الدرس
1. `code/thisloss.cjs` (المخرج: `code/thisloss.out`)
2. `code/callbasic.cjs` (المخرج: `code/callbasic.out`)
3. `code/applybasic.cjs` (المخرج: `code/applybasic.out`)
4. `code/callvsapply.cjs` (المخرج: `code/callvsapply.out`)
5. `code/spreadvsapply.cjs` (المخرج: `code/spreadvsapply.out`)
6. `code/bindbasic.cjs` (المخرج: `code/bindbasic.out`)
7. `code/bindonce.cjs` (المخرج: `code/bindonce.out`)
8. `code/boundname.cjs` (المخرج: `code/boundname.out`)
9. `code/bindpartial.cjs` (المخرج: `code/bindpartial.out`)
10. `code/bindnew.cjs` (المخرج: `code/bindnew.out`)
11. `code/borrow.cjs` (المخرج: `code/borrow.out`)
12. `code/nullthis.cjs` (المخرج: `code/nullthis.out`)
13. `code/callbackfix.cjs` (المخرج: `code/callbackfix.out`)
14. `code/removebind.cjs` (المخرج: `code/removebind.out`)
15. `code/polyfillbind.cjs` (المخرج: `code/polyfillbind.out`)
16. `code/thisdefaults.cjs` (المخرج: `code/thisdefaults.out`)

## التشغيل
`cd code` ثم `node thisloss.cjs` وقارن بـ`thisloss.out`. التفاصيل في `code/HOW-TO-RUN.txt`.
