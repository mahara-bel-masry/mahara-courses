# الدرس ٢٧ الجزء التاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في الحزمة مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء التاني متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب: الأول للترتيب الأساسي، والتاني للطابور الإضافي، والتالت للانتظار جوه دالة، والرابع للتايمر والمرحلة اللي بعد الكود، والخامس للتجويع، والسادس لتجميع الحقائق، ومعاهم سكريبت توليد وملف أسماء وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي رقم بعده مش مسند. وخد نسخة من مجلد النواتج قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه أربعتاشر سطر، والمجلد كله فيه خمستاشر مدخل في المستوى الأول، والناقص في القايمة سكريبت التوليد وملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة ومعاهم ملف التوليد.

2. شغّل التجربة الأولى، واكتب الترتيب المتوقع قبل التشغيل.

3. قارن اللي كتبته بملف ناتج التجربة الأولى.

4. شغّل التجربة التانية، وشوف مكان الطابور الإضافي في الترتيب.

5. شغّل التجربة التالتة، وعد السطور الخمسة.

6. شغّل التجربة الرابعة، وسجل ترتيب التايمر والمرحلة اللي بعد الكود.

7. شغّل التجربة الخامسة، وقارن عدد خطوات السلسلة بالرقم اللي مع التايمر.

8. غيّر عدد خطوات السلسلة لرقم أصغر، وشغّل تاني، وقارن الرقمين.

9. رجّع عدد الخطوات زي ما كان، واتأكد إن الناتج رجع زي الأول.

10. شغّل ملف التجميع، واتأكد إنه بيطبع سبع سطور.

11. شغّل ملف التوليد، وقارن بصمة كل ملف بالبصمة اللي في ملف البصمات.

12. اكتب في ملف التسليم ترتيب التجربة الأولى بس.

## exp_await.cjs

```
async function inner() { console.log('inner before await'); await null; console.log('inner after await'); }
console.log('outer before call');
inner();
console.log('outer after call');
Promise.resolve().then(() => console.log('promise in main'));
```

## exp_await.out

```
outer before call
inner before await
outer after call
inner after await
promise in main
```

## exp_nexttick.cjs

```
console.log('sync first');
setTimeout(() => console.log('timeout last'), 0);
Promise.resolve().then(() => console.log('promise after nextTick'));
process.nextTick(() => console.log('nextTick before promise'));
```

## exp_nexttick.out

```
sync first
nextTick before promise
promise after nextTick
timeout last
```

## exp_order.cjs

```
const out = [];
const say = (s) => { out.push(s); console.log(s); };
say('sync start');
setTimeout(() => say('timeout zero'), 0);
Promise.resolve().then(() => say('promise then'));
queueMicrotask(() => say('queueMicrotask'));
say('sync end');
setTimeout(() => console.log('steps: ' + out.length), 10);
```

## exp_order.out

```
sync start
sync end
promise then
queueMicrotask
timeout zero
steps: 5
```

## exp_report.cjs

```
const lines = [
  'queues: two',
  'sync steps in first experiment: two',
  'microtask steps in first experiment: two',
  'timer steps in first experiment: one',
  'nextTick queue: before microtask queue',
  'setImmediate and setTimeout zero: order changes with the phase',
  'starvation chain target: five thousand',
];
lines.forEach((l) => console.log(l));
```

## exp_report.out

```
queues: two
sync steps in first experiment: two
microtask steps in first experiment: two
timer steps in first experiment: one
nextTick queue: before microtask queue
setImmediate and setTimeout zero: order changes with the phase
starvation chain target: five thousand
```

## exp_starvation.cjs

```
let count = 0;
const target = 5000;
setTimeout(() => console.log('timer fired after microtasks: ' + count), 0);
function chain() { count += 1; if (count < target) Promise.resolve().then(chain); else console.log('chain finished: ' + count); }
Promise.resolve().then(chain);
```

## exp_starvation.out

```
chain finished: 5000
timer fired after microtasks: 5000
```

## exp_timers.cjs

```
setTimeout(() => console.log('setTimeout zero'), 0);
setImmediate(() => console.log('setImmediate'));
console.log('sync line');
```

## exp_timers.out

```
sync line
setTimeout zero
setImmediate
```

## file_list.txt

```
exp_await.cjs
exp_await.out
exp_nexttick.cjs
exp_nexttick.out
exp_order.cjs
exp_order.out
exp_report.cjs
exp_report.out
exp_starvation.cjs
exp_starvation.out
exp_timers.cjs
exp_timers.out
regen.sh
```

## regen.sh

```
#!/bin/sh
set -e
for f in exp_order exp_nexttick exp_await exp_timers exp_starvation exp_report; do
  node "$f.cjs" > "$f.out"
done
ls -1 *.cjs *.out regen.sh | sort > file_list.txt
sha256sum *.cjs *.out file_list.txt regen.sh > sha256sums.txt
```

## sha256sums.txt

```
3bc83c0ed94e5d29d0d3cdd4740a1d61c069a056f026016dc2a4920f4cd7bb73  exp_await.cjs
80ce0807af3a478471b8a9ddee3a8d1f0031e1f8a744c7ba5186e4d0c1cee0af  exp_nexttick.cjs
3c7584454b9b71e2628a71ec9eab70d747da209029f28b39446b1c0c0ce225d9  exp_order.cjs
eb78ba1361397dc2256508983c32ebd8846a62dc99de94b0c4ca4aaec1bb74ac  exp_report.cjs
7584b22b45e2fe618ac01322ae86e55cf959b3447d3b1543f16652ae09f27ade  exp_starvation.cjs
683a1e8fbf3fc06fc1040fe797ab532098823e10b8ef286913ce2d25aa5e15c4  exp_timers.cjs
7b4990ad28b90d4f243e0ab7df5f102281ba396755878848a2d61d9612cb0dc4  exp_await.out
cae8c8ba1107010f3105b44ac5be0aaa9240baa7ad1c6fe0d22f90f876b05555  exp_nexttick.out
4482030c91af1486f24cdd27bf5805513ebbd7c5833c6ac9086c1a8c379ec156  exp_order.out
f0c2d3ead80bb8d5432a77cfe18397d4f1f90dc1be9e74eedffc7f601485fe8d  exp_report.out
51d2bf0e0ff1de9890f69adb305bd48920c502f340846afeb103ec7193fc224c  exp_starvation.out
f995163c39db239e7818d0b6efad5f253267544076112653998777206bd63e25  exp_timers.out
99f9da3895dcd07d8a928f79457c359a226a5e7e5d46693cdefa22e5aa39c941  file_list.txt
2d4627e68524c273a91a20548e6c8d0622224e1fb9fefacc25bf5c9ea150b9b8  regen.sh
```
