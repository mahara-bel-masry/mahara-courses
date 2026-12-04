# الدرس الستاشر: Immutability، نسخ سطحي وعميق وقفل الكائنات

الكورس الأول من دبلومة الجافاسكريبت المتقدمة (Advanced JavaScript)، الجزء 18 في السلسلة.

## الفيديوهات
- الجزء الأول (25:50): https://youtu.be/XY5h7pZ5cYk
- الجزء التاني (27:39): https://youtu.be/biQZwraPAr8

## ملخص
الدرس بيشرح إزاي تقفل الكائنات وتنسخها: freeze وحدوده، والفرق بين const وfreeze، والنسخ السطحي بـspread وassign وslice، والنسخة العميقة بـstructuredClone وإيه اللي بيحافظ عليه وإيه اللي بيضيع، وليه JSON مش نسخة عميقة سليمة، والتحديث بدون تغيير الأصل، وتجميد الـclass.

## محتوى الفولدر
- `code/`: ملفات الأمثلة (16 ملف `.cjs` وملف `.out` بنفس الاسم لكل واحد)، و`HOW-TO-RUN.txt`.

## الملفات
- `code/arrayimmut.cjs` (المخرج: `code/arrayimmut.out`)
- `code/assignslice.cjs` (المخرج: `code/assignslice.out`)
- `code/constvsfreeze.cjs` (المخرج: `code/constvsfreeze.out`)
- `code/deepfreezefn.cjs` (المخرج: `code/deepfreezefn.out`)
- `code/freezebasic.cjs` (المخرج: `code/freezebasic.out`)
- `code/immupdate.cjs` (المخرج: `code/immupdate.out`)
- `code/immutclass.cjs` (المخرج: `code/immutclass.out`)
- `code/jsonclone.cjs` (المخرج: `code/jsonclone.out`)
- `code/shallowfreeze.cjs` (المخرج: `code/shallowfreeze.out`)
- `code/spreadshallow.cjs` (المخرج: `code/spreadshallow.out`)
- `code/structuredbasic.cjs` (المخرج: `code/structuredbasic.out`)
- `code/structuredclass.cjs` (المخرج: `code/structuredclass.out`)
- `code/structuredcycles.cjs` (المخرج: `code/structuredcycles.out`)
- `code/structuredfail.cjs` (المخرج: `code/structuredfail.out`)
- `code/structuredtransfer.cjs` (المخرج: `code/structuredtransfer.out`)
- `code/structuredtypes.cjs` (المخرج: `code/structuredtypes.out`)

## التشغيل
`cd code` ثم `node freezebasic.cjs` وقارن بـ`freezebasic.out`. التفاصيل في `code/HOW-TO-RUN.txt`.
