README — أمثلة الدرس التاسع (الـthis والقواعد الأربعة)

كل ملف .cjs ليه ملف .out فيه المخرج المتوقع من تشغيل حقيقي على Node.

طريقة التشغيل:
  node thisbasic.cjs
  ثم قارن المخرج بالملف thisbasic.out

الملفات:
arrowbasic.cjs
  الـarrow بياخد القيمة من النطاق، ومفيش arguments خاصة بيه
bindbasic.cjs
  bind: دالة جديدة مربوطة، والربط التاني مش بيغلب الأول
bindpartial.cjs
  التطبيق الجزئي بالربط، وربط كذا دالة لنفس الكائن
callapply.cjs
  النداء الصريح: call وapply والفرق بينهم
callbacks.cjs
  الـcallbacks والـpromises: اللي بينادي هو اللي بيحدد
classes.cjs
  الـthis جوه الكلاس: method وarrow field وstatic
detached.cjs
  فقدان الـthis، وتلات حلول: arrow وbind وغلاف
events.cjs
  المستمعين: الربط، والإزالة بإشارة مختلفة
globalobject.cjs
  الكائن العام: globalThis والكتابة عليه
measure.cjs
  القياس: القيمة في كل شكل، وعدد النداءات
methodcall.cjs
  النداء كـmethod: الكائن اللي قبل النقطة الأخيرة
modulethis.cjs
  المستوى الأعلى في الموديول والـIIFE
newcall.cjs
  النداء بـnew، وإرجاع كائن من المنشئ، وnew مع bind
orderrules.cjs
  ترتيب القواعد: new ثم bind ثم النقطة ثم المباشر
sloppyleak.cjs
  الكود المرن بيكتب على الكائن العام
strictmode.cjs
  الصارم: الخطأ الظاهر في النداء المباشر
thisbasic.cjs
  النداء المباشر: this بيبقى undefined في الكود الصارم
tools.cjs
  أدوات الكشف: الاختبار بدل التخمين

ملاحظة: الأرقام في المخرجات من جهاز واحد، والقواعد هي اللي ثابتة.
