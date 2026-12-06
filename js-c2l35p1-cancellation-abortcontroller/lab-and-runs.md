# الدرس ٣٥ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في الحزمة مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء الأول متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب، وكلها عن الإلغاء بـ AbortController: حالة الإشارة والسبب، وتحويل الإلغاء لخطأ، والمستمعين على الإشارة، والمهلة اللي بتحمي الشغل، والسباق بين وعدين، ومجموعة أوعاد كل واحد بإشارته. ومعاهم سكريبت توليد وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من مجلد النواتج قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

## الناتج المتوقع لكل تجربة

| الملف | بيعمل إيه | الناتج المتوقع |
| --- | --- | --- |
| `exp_signal.cjs` | بيسأل عن حالة الإشارة قبل الإلغاء وبعده، وبيقبض السبب اللي اتبعت مع الإلغاء. | `before abort: false` / `after abort: true` / `reason: user left` |
| `exp_abort_err.cjs` | بيحوّل الإلغاء لخطأ اسمه AbortError، والوعد بيترفض بيه وبيستقر بعد كده. | `caught name: AbortError` / `settled` |
| `exp_listener.cjs` | بيسجل مستمعين اتنين على نفس الإشارة، والاتنين بيشتغلوا مع بعض في نفس اللحظة. | `fired before: 0` / `fired after: 11` / `aborted: true` |
| `exp_timeout.cjs` | بيولّد إشارة بمهلة، والشغل بيكمل لآخره حتى بعد ما المهلة تتشال. | `guard aborted: timeout` / `guard cleared` / `work value: finished` |
| `exp_race.cjs` | بيسابق وعد بطيء مع تايمر سريع، والخاسر بيكمل شغله برضه. | `winner: timer` / `slow still finished` |
| `exp_many.cjs` | بيشغّل خمس شغلانات، وبيلغي اتنين منهم بس، والنتيجة بتتجمع في قايمة واحدة. | `results: ok,AbortError,ok,AbortError,ok` / `ok count: 3` / `abort count: 2` |

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة ومعاهم سكريبت التوليد.

2. شغّل تجربة الإشارة، وسجّل حالة الإشارة قبل الإلغاء وبعده، والسبب اللي اطبع.

3. شغّل تجربة الخطأ، وسجّل اسم الخطأ اللي اتقبض عليه، وسجّل إن الوعد استقر بعد كده.

4. شغّل تجربة المستمعين، وسجّل الرقم اللي طلع بعد الإلغاء، وفسّر ليه هو مجموع الرقمين.

5. شغّل تجربة المهلة، وسجّل إن الإشارة اتلغت، وإن التايمر اتشال، وإن الشغل كمل لآخره.

6. شغّل تجربة السباق، وسجّل مين كسب، والسطر اللي طلع بعد السباق من الخاسر.

7. شغّل تجربة المجموعة، وسجّل عدد السليم وعدد الملغي، وقارنهم بخمسة.

8. شغّل سكريبت التوليد من جوه المجلد، واتأكد إن سطر REGENOK اطبع، وقارن البصمات.

9. اكتب في ملف التسليم جدول فيه كل تجربة، والخطأ اللي طلع، وهل الشغل كمل، وعدد المستمعين.

## exp_signal.cjs

```
const c = new AbortController();
console.log('before abort:', c.signal.aborted);
c.abort('user left');
console.log('after abort:', c.signal.aborted);
console.log('reason:', String(c.signal.reason));
```

## exp_signal.out

```
before abort: false
after abort: true
reason: user left
```

## exp_abort_err.cjs

```
function task(signal) {
  return new Promise((resolve, reject) => {
    const t = setTimeout(() => resolve('done'), 200);
    signal.addEventListener('abort', () => {
      clearTimeout(t);
      const e = new Error('aborted');
      e.name = 'AbortError';
      reject(e);
    });
  });
}
const c = new AbortController();
const p = task(c.signal).then(() => console.log('resolved')).catch((e) => console.log('caught name:', e.name));
setTimeout(() => c.abort(), 50);
p.then(() => console.log('settled'));
```

## exp_abort_err.out

```
caught name: AbortError
settled
```

## exp_listener.cjs

```
let fired = 0;
const c = new AbortController();
c.signal.addEventListener('abort', () => { fired += 1; });
c.signal.addEventListener('abort', () => { fired += 10; });
console.log('fired before:', fired);
c.abort();
console.log('fired after:', fired);
console.log('aborted:', c.signal.aborted);
```

## exp_listener.out

```
fired before: 0
fired after: 11
aborted: true
```

## exp_timeout.cjs

```
function withTimeout(ms) {
  const c = new AbortController();
  const t = setTimeout(() => c.abort('timeout'), ms);
  return { signal: c.signal, done: () => clearTimeout(t) };
}
const guard = withTimeout(60);
const work = new Promise((resolve) => setTimeout(() => resolve('finished'), 200));
work.then((v) => console.log('work value:', v));
guard.signal.addEventListener('abort', () => console.log('guard aborted:', String(guard.signal.reason)));
setTimeout(() => { guard.done(); console.log('guard cleared'); }, 150);
```

## exp_timeout.out

```
guard aborted: timeout
guard cleared
work value: finished
```

## exp_race.cjs

```
const slow = new Promise((resolve) => setTimeout(() => { console.log('slow still finished'); resolve('slow'); }, 150));
const timer = new Promise((resolve) => setTimeout(() => resolve('timer'), 50));
Promise.race([slow, timer]).then((winner) => console.log('winner:', winner));
```

## exp_race.out

```
winner: timer
slow still finished
```

## exp_many.cjs

```
function job(name, signal) {
  return new Promise((resolve, reject) => {
    const t = setTimeout(() => resolve(name), 120);
    signal.addEventListener('abort', () => {
      clearTimeout(t);
      const e = new Error('aborted');
      e.name = 'AbortError';
      reject(e);
    });
  });
}
const controllers = [0, 1, 2, 3, 4].map(() => new AbortController());
const jobs = controllers.map((c, i) => job('job' + i, c.signal).then(() => 'ok', (e) => e.name));
setTimeout(() => { controllers[1].abort(); controllers[3].abort(); }, 40);
Promise.all(jobs).then((r) => {
  console.log('results:', r.join(','));
  console.log('ok count:', r.filter((x) => x === 'ok').length);
  console.log('abort count:', r.filter((x) => x === 'AbortError').length);
});
```

## exp_many.out

```
results: ok,AbortError,ok,AbortError,ok
ok count: 3
abort count: 2
```

## regen.sh

```
#!/bin/sh
set -e
for f in exp_*.cjs; do node "$f" > "${f%.cjs}.out"; done
sha256sum exp_*.cjs exp_*.out regen.sh > sha256sums.txt
```

## sha256sums.txt

```
9535e3553ac42906a170817a998de9866fc978cf589977ef703cf05517d85b80  exp_abort_err.cjs
995f3df3dd7bf4338ff37e3f757d2bf46874786952b42b21d8f72099e5d848b3  exp_listener.cjs
e8868f76163f040e41aaa2746fe3601937deed931ec1c62c1adc060a5746b557  exp_many.cjs
365ce3a90bc015b091d55a6d8df2147999ddcb33fcdf9cbba2f496cc82cd08c3  exp_race.cjs
dce47f68d095e22188e628545b5eeb479471f89a372997de4d2e67558ef2c0b5  exp_signal.cjs
c7ee0a7992710404c11584ab29967e50544462e63c546de21dd2a6957f7d190c  exp_timeout.cjs
620e53f3548ea8d094e4a1a5d571ae09c0ccbd0153a07f696dc40184e2642efd  exp_abort_err.out
e909320d1049c2b5715ff85c623bfa24c54d8878a3cd4705ac205211f1228e3f  exp_listener.out
e5d412a09d0d65ac42d9b711db3819ebd58fc7c1bc2df19e3f5a885f6c01fcbf  exp_many.out
b5a4d5e7c4e90cd098ab1afc58c8b0e0ea63f8262cbee060151217534f6d7f4a  exp_race.out
6c9d913adfb697145000757c084a237c1c5cbf0ffe71e1e0d1aa8a31b1ab8472  exp_signal.out
92c25855d6d596dd24247b847787c544aca58d428e2b64ee123c122f53874975  exp_timeout.out
717e27761d19501d3468b8e7949ab5771d388cf59f928f576407b2eb6c0cd625  regen.sh
```
