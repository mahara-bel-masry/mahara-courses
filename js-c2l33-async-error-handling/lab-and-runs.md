# الدرس ٣٣ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في الحزمة مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء الأول متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب: الأول للمحاولة، والتاني للسلسلة، والتالت للرفض المتروك، والرابع للتجميع، والخامس للإنهاء، والسادس للرمي من جديد، ومعاهم سكريبت توليد وملف أسماء وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من مجلد النواتج قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه أربعتاشر سطر، والمجلد كله فيه خمستاشر مدخل، والناقص في القايمة ملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة مع سكريبت التوليد وملف البصمات، وخد نسخة قبل أي تشغيل.

2. شغل سكريبت التوليد، وسجل سطر النجاح، وقارن البصمات بالنسخة اللي خدتها قبله.

3. شغل ملف المحاولة، وسجل السطرين اللي طلعوا، وحدد في أي سطر اتلقط الخطأ.

4. شغل ملف السلسلة، وسجل ترتيب السطر المتزامن بالنسبة لسطر الالتقاط.

5. شغل ملف الرفض المتروك، وسجل مين استقبل الرفض، وامتى ظهر بالنسبة للسطر المتزامن.

6. شغل ملف التجميع، وسجل عدد الأخطاء المجمعة، وأسماء الأعضاء بالترتيب.

7. شغل ملف الإنهاء، وسجل ترتيب سطر الإنهاء بالنسبة لسطر الالتقاط وسطر الإكمال.

8. شغل ملف الرمي من جديد، وسجل رسالة الطبقة اللي فوق، وقارنها برسالة السلسلة.

9. اكتب في ملف التسليم جدول فيه كل تجربة، والمكان اللي استقبل الخطأ، والسطر اللي بيثبت كلامك.

10. شيل سطر catch من ملف المحاولة، وشغل من جديد، وسجل اللي بيحصل في الناتج.

11. رجع الملف زي ما كان، وشغل سكريبت التوليد، وقارن البصمات بالنسخة الأصلية.

12. راجع الجدول على الدرس، واتأكد إن كل حكم وراه سطر مطبوع، وإن اللي مش مقاس مكتوب على إنه مش مقاس.


## exp_aggregate.cjs

```
const errs = [new Error('one'), new Error('two'), new Error('three')];
const agg = new AggregateError(errs, 'many');
console.log('aggregate', agg.errors.length);
agg.errors.forEach((e) => console.log('member', e.message));
```

## exp_aggregate.out

```
aggregate 3
member one
member two
member three
```

## exp_catch.cjs

```
async function boom() {
  throw new Error('boom');
}
(async () => {
  try {
    await boom();
  } catch (e) {
    console.log('try caught', e.message);
  }
  console.log('after try');
})();
```

## exp_catch.out

```
try caught boom
after try
```

## exp_chain_catch.cjs

```
Promise.reject(new Error('boom')).catch((e) => console.log('chain caught', e.message));
console.log('sync end');
```

## exp_chain_catch.out

```
sync end
chain caught boom
```

## exp_finally.cjs

```
async function run() {
  try {
    throw new Error('boom');
  } catch (e) {
    console.log('caught', e.message);
  } finally {
    console.log('finally ran');
  }
}
run().then(() => console.log('done after finally'));
```

## exp_finally.out

```
caught boom
finally ran
done after finally
```

## exp_rethrow.cjs

```
async function inner() {
  try {
    throw new Error('boom');
  } catch (e) {
    throw new Error('wrapped ' + e.message);
  }
}
inner().catch((e) => console.log('outer caught', e.message));
console.log('sync end');
```

## exp_rethrow.out

```
sync end
outer caught wrapped boom
```

## exp_unhandled.cjs

```
process.on('unhandledRejection', (e) => console.log('unhandled caught', e.message));
Promise.reject(new Error('boom'));
console.log('script end');
```

## exp_unhandled.out

```
script end
unhandled caught boom
```

## file_list.txt

```
exp_aggregate.cjs
exp_aggregate.out
exp_catch.cjs
exp_catch.out
exp_chain_catch.cjs
exp_chain_catch.out
exp_finally.cjs
exp_finally.out
exp_rethrow.cjs
exp_rethrow.out
exp_unhandled.cjs
exp_unhandled.out
regen.sh
```

## regen.sh

```
#!/bin/sh
set -e
for f in exp_catch exp_chain_catch exp_unhandled exp_aggregate exp_finally exp_rethrow; do
  node "$f.cjs" > "$f.out"
done
ls -1 *.cjs *.out regen.sh | sort > file_list.txt
sha256sum *.cjs *.out file_list.txt regen.sh > sha256sums.txt
```

## sha256sums.txt

```
667cb0b14a030a052d6a1baf4e12037e71651f52dbf4e47c3d5b88433f7e8b9b  exp_aggregate.cjs
b82673c5fd13d05d7bcd698a7d934e28740966a1ab236db73e7be271f223739e  exp_catch.cjs
0ab4846a1510fa789cfc593561308854bc59884b72c5536251fcb6d40e49e889  exp_chain_catch.cjs
ff05edcc8708f7b87599b7ef3f785937a602f315a82a6f4be56a0ee33fe2e978  exp_finally.cjs
ebd9d2c73e55f86d0125c4009d6cda7a16f19922ad35ab63d8f647785a94dc47  exp_rethrow.cjs
a81acc81b38bbeb21b1db84b2cda25007df8b1cf0fe6862fce6314e01bc92195  exp_unhandled.cjs
40b37ee09d970c1239a48504ab486cd59049674d7796a78b725edaad6e690176  exp_aggregate.out
9d68e07433e3da6cf2eea7096c0879cfc605ee5464d3c788c50103a4ddd7acb3  exp_catch.out
f1677198d2df363ce0f83b3aa2e9f590a03bacc5d8fabc22e64bf39393c46325  exp_chain_catch.out
15ef5733fe4ab46d9cde92f9831ce91cf4353ab0b8866f26b9c03374ed5ac179  exp_finally.out
c6174dc4e3b4cd2f019eec2b69332b0dfa3ddb513eaa3fa993371bad69bde40b  exp_rethrow.out
c71aafc184d3287b4ef0c94b88e00a934198f07006cfbf178353703db401cad4  exp_unhandled.out
fdcacc5318e09c1bd4b16f78847161968684d9ddcde7f9bfee770a767949ce70  file_list.txt
91f28840a4663b36769589182c942a2677b64b41414b03f699db583af8e0dd91  regen.sh
```
