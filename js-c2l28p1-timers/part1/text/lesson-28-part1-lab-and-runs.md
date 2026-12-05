# الدرس ٢٨ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في الحزمة مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء الأول متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب: الأول للترتيب الأساسي، والتاني لتظبيط الأرقام الصغيرة، والتالت لسلسلة التايمرات، والرابع للتكرار، والخامس للحمل، والسادس للحجب، ومعاهم سكريبت توليد وملف أسماء وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي رقم بعده مش مسند. وخد نسخة من مجلد النواتج قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه تلتاشر سطر، والمجلد كله فيه خمستاشر مدخل في المستوى الأول، والناقص في القايمة سكريبت التوليد وملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة ومعاهم سكريبت التوليد.

2. شغّل التجربة الأولى، واكتب الترتيب المتوقع قبل التشغيل.

3. قارن اللي كتبته بملف ناتج التجربة الأولى.

4. شغّل التجربة التانية، وسجّل وقت كل تايمر من التلاتة.

5. شغّل التجربة التالتة، واجمع الفترات الخمسة بنفسك.

6. شغّل التجربة الرابعة، وقارن العدد المتوقع بالعدد المطبوع.

7. شغّل التجربة الخامسة، واقرا التأخير اللي طلع لكل الطلبات.

8. شغّل التجربة السادسة، وقارن وقت الحجب بوقت التنفيذ.

9. غيّر رقم في التجربة الأولى لرقم أكبر، وشغّل تاني، وقارن الترتيب.

10. شغّل سكريبت التوليد، وقارن بصمة كل ملف بالبصمة اللي في ملف البصمات.

11. اكتب في ملف التسليم جدول فيه الرقم المكتوب والرقم المطبوع لكل تجربة.

## exp_block.cjs

```
const t0 = Date.now();
setTimeout(() => console.log('fired after', Date.now() - t0), 10);
const end = Date.now() + 80;
while (Date.now() < end) {}
console.log('blocked', Date.now() - t0);
```

## exp_block.out

```
blocked 80
fired after 84
```

## exp_chain.cjs

```
let last = Date.now();
const t0 = last;
let n = 0;
function step() {
  const now = Date.now();
  console.log('gap', now - last);
  last = now;
  n += 1;
  if (n < 5) setTimeout(step, 10);
  else console.log('total', now - t0);
}
setTimeout(step, 10);
```

## exp_chain.out

```
gap 10
gap 13
gap 11
gap 10
gap 11
total 55
```

## exp_clamp.cjs

```
const t0 = Date.now();
setTimeout(() => console.log('zero', Date.now() - t0), 0);
setTimeout(() => console.log('one', Date.now() - t0), 1);
setTimeout(() => console.log('four', Date.now() - t0), 4);
```

## exp_clamp.out

```
zero 1
one 4
four 5
```

## exp_interval.cjs

```
let ticks = 0;
const t0 = Date.now();
const id = setInterval(() => { ticks += 1; }, 10);
setTimeout(() => {
  clearInterval(id);
  console.log('ticks', ticks);
  console.log('elapsed', Date.now() - t0);
}, 120);
```

## exp_interval.out

```
ticks 11
elapsed 124
```

## exp_load.cjs

```
const t0 = Date.now();
const late = [];
for (let i = 0; i < 20; i += 1) setTimeout(() => { late.push(Date.now() - t0 - 5); }, 5);
const end = Date.now() + 50;
while (Date.now() < end) {}
setTimeout(() => {
  console.log('count', late.length);
  console.log('lateness first', late[0]);
  console.log('lateness last', late[late.length - 1]);
}, 60);
```

## exp_load.out

```
count 20
lateness first 45
lateness last 45
```

## exp_order.cjs

```
console.log('start');
setTimeout(() => console.log('timeout zero'), 0);
console.log('sync end');
```

## exp_order.out

```
start
sync end
timeout zero
```

## file_list.txt

```
exp_block.cjs
exp_block.out
exp_chain.cjs
exp_chain.out
exp_clamp.cjs
exp_clamp.out
exp_interval.cjs
exp_interval.out
exp_load.cjs
exp_load.out
exp_order.cjs
exp_order.out
regen.sh
```

## regen.sh

```
#!/bin/sh
set -e
for f in exp_order exp_chain exp_interval exp_block exp_load exp_clamp; do
  node "$f.cjs" > "$f.out"
done
ls -1 *.cjs *.out regen.sh | sort > file_list.txt
sha256sum *.cjs *.out file_list.txt regen.sh > sha256sums.txt
```

## sha256sums.txt

```
f510a62ceb6bcb55822fba8f1ab8d2d3098865865472ba6e04b0ecc3d1c577d6  exp_block.cjs
a12835a1a5d45ea7581ece0b7e05f621ca17f0618f4f4841b79b0ff58d090681  exp_chain.cjs
d466846074db50e1fe3c98337891a2cc5cddbf31f86ee092504cc3f68e482298  exp_clamp.cjs
5ad39b1267d88a129605d161c1150019a6ea308ed8c9b03ef883d1d5c2e3611c  exp_interval.cjs
e291039f1e16e5ca0cc0ea8db8093964d52ab8f6d2f4cbfbb92092ee806cab7a  exp_load.cjs
892b699c3ff7c39dfe47dbaac860312e4df3c2669255150330b45d413493038b  exp_order.cjs
f3d3ad847add4032ddd85f727f385157fd4d170bfeae6d4809e0393338c39c2a  exp_block.out
d5023b4b5311d317b9d8260660ef1ecca96720d524ebea2edb5d20648fe459e1  exp_chain.out
18e795472a1aa1ccb7c9f0a495d7bc9279be7582db4df5fe16302d28084f86c7  exp_clamp.out
a7434ec6c0eee141393d2820b88643aaa77a42001aade90fb764cf1c292296de  exp_interval.out
e51bac07ab940d0e8712ec5c4bb2885438ba1329c94ab0505220804d8f6ebeeb  exp_load.out
284646de9d14e164438186857fe77fd392e8dc5a1e782b9345a9b201c032fd88  exp_order.out
da1f454d4e9e5808442a784bec978b08b163092daeabab07ffadec16df1eeb0f  file_list.txt
2b8cac4dccb25874c9c56226216d202bf1bcf72c5c431b2920aadaf838a48e72  regen.sh
```
