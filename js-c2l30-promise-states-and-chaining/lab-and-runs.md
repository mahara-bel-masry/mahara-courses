# الدرس ٣٠ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في الحزمة مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء الأول متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب: الأول للحالات والتثبيت، والتاني لترتيب then، والتالت للسلسلة، والرابع للخطأ، والخامس للقيمة اللي بتضيع، والسادس لـ finally، ومعاهم سكريبت توليد وملف أسماء وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من مجلد النواتج قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه تلتاشر سطر، والمجلد كله فيه خمستاشر مدخل في المستوى الأول، والناقص في القايمة سكريبت التوليد وملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة ومعاهم سكريبت التوليد.

2. شغّل التجربة الأولى، وسجّل الحالة والقيمة لكل نسخة، وحدد القرار اللي اتجاهل.

3. شغّل التجربة التانية، وسجّل ترتيب السطور التلاتة، وحدد مكان سطر then.

4. شغّل التجربة التالتة، وسجّل قيمة كل خطوة، وقارن الخطوة الأخيرة بالخطوة اللي قبلها.

5. شغّل التجربة الرابعة، وسجّل سطر الخطأ، واتأكد إن السطر اللي بعده طلع.

6. شغّل التجربة الخامسة، وسجّل القيمة اللي وصلت للخطوة التانية.

7. شغّل التجربة السادسة، وسجّل ترتيب سطور finally مع الحالتين.

8. اكتب في ملف التسليم جدول فيه الحالة والقيمة لكل نسخة في التجربة الأولى.

9. غيّر مكان القرار التاني في التجربة الأولى، وشغّل من جديد، وقارن السطور.

10. رجّع الملف زي ما كان، وشغّل سكريبت التوليد، وقارن البصمات.

11. اكتب في ملف التسليم سطر واحد لكل تجربة، وفيه الترتيب اللي طلع.

## exp_chain.cjs

```
Promise.resolve(1)
  .then((v) => { console.log('step', v); return v + 1; })
  .then((v) => { console.log('step', v); return v + 1; })
  .then((v) => { console.log('step', v); return v + 1; })
  .then((v) => console.log('last', v));
```

## exp_chain.out

```
step 1
step 2
step 3
last 4
```

## exp_error.cjs

```
Promise.reject(new Error('boom'))
  .then(() => console.log('not reached'))
  .catch((e) => console.log('caught', e.message))
  .then(() => console.log('after catch'));
```

## exp_error.out

```
caught boom
after catch
```

## exp_finally.cjs

```
Promise.resolve('ok')
  .finally(() => console.log('finally one'))
  .then((v) => console.log('value', v));
Promise.reject(new Error('bad'))
  .finally(() => console.log('finally two'))
  .catch((e) => console.log('caught', e.message));
```

## exp_finally.out

```
finally one
finally two
value ok
caught bad
```

## exp_missing_return.cjs

```
Promise.resolve(2)
  .then((v) => { console.log('first', v); Promise.resolve(v * 10); })
  .then((v) => console.log('second', v));
```

## exp_missing_return.out

```
first 2
second undefined
```

## exp_states.cjs

```
class Tiny {
  constructor(executor) {
    this.state = 'pending';
    this.value = undefined;
    const settle = (next) => (v) => {
      if (this.state !== 'pending') { console.log('second settle ignored'); return; }
      this.state = next;
      this.value = v;
    };
    executor(settle('fulfilled'), settle('rejected'));
  }
}
const a = new Tiny((ok, fail) => { ok('value'); fail('again'); });
console.log('a state', a.state, 'value', a.value);
const b = new Tiny((ok, fail) => { fail('boom'); });
console.log('b state', b.state, 'value', b.value);
const c = new Tiny(() => {});
console.log('c state', c.state);
```

## exp_states.out

```
second settle ignored
a state fulfilled value value
b state rejected value boom
c state pending
```

## exp_then_order.cjs

```
console.log('sync start');
Promise.resolve('x').then(() => console.log('then ran'));
console.log('sync end');
```

## exp_then_order.out

```
sync start
sync end
then ran
```

## file_list.txt

```
exp_chain.cjs
exp_chain.out
exp_error.cjs
exp_error.out
exp_finally.cjs
exp_finally.out
exp_missing_return.cjs
exp_missing_return.out
exp_states.cjs
exp_states.out
exp_then_order.cjs
exp_then_order.out
regen.sh
```

## regen.sh

```
#!/bin/sh
set -e
for f in exp_states exp_then_order exp_chain exp_error exp_missing_return exp_finally; do
  node "$f.cjs" > "$f.out"
done
ls -1 *.cjs *.out regen.sh | sort > file_list.txt
sha256sum *.cjs *.out file_list.txt regen.sh > sha256sums.txt
```

## sha256sums.txt

```
6594a7d79b5f5622cd82fbf5de63b2de760aa954531f3f8f80299ff39cccdaa5  exp_chain.cjs
15e703d0064a19cbdef7bda8bd0cf32d48889dc79d044ff73bee62a33e4e1790  exp_error.cjs
e9d81d86d5e72e44a86b91d45f28c9f1df9648f496a28fe8554d2bc2ab6258dd  exp_finally.cjs
c47d5929cececf3ef060c8516b2387993fe91470fe4721ea39193fa59a90e74d  exp_missing_return.cjs
4311618216ed2f3c2feb01071407ca9215d6b9beacb82473f382ceae5e8a72de  exp_states.cjs
778df5e662cbe524394ecd64561a25f13d25a91ff0ea9c7ec542e50e23d453bb  exp_then_order.cjs
1390ed3e19e5af8a73a2faf7d00f23d6a4cc00932bfe53fc111469d412218b9f  exp_chain.out
65a7b1ac042c7a317ecf2bd2fb46c7676608bc34ea2460a1b45af8a0715adfd1  exp_error.out
7683fdeff49f870c8297e757793767adce6c77cb142e94fa06102ea7714a060a  exp_finally.out
145c796343668369f8152a8e67c9229633a119a7ad54f9242e7ed8fcdb8a28e9  exp_missing_return.out
7b2ef6187f80a78768ccbd3e70c466cb4d4e26bd4a8c2580bc3c00ed8a1b0f9d  exp_states.out
cb7b3a503e4c148d6221ec77445a76cdca392567920f5e922c314cc28e8f25a9  exp_then_order.out
a266d2fdbd01c1dc86aa3560ed240a9112ca9aa6135e9eb1457b4aa0c060985c  file_list.txt
86cdde3203689b62f58c5d5ce288356106d37486606082c54ae0731154be31fb  regen.sh
```
