# الدرس ٥٥ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في المشروع مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء الأول متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب وست ملفات ناتج: تجربة للتصدير المهجور، وتجربة للملف اللي بيجمع التصديرات، وتجربة للأثر الجانبي، وتجربة للنداء النقي، وتجربة للكود الميت، وتجربة للتحميل الديناميكي. ومعاهم مشروع المصدر وملف الصفحة وملف الإعداد وسكريبت توليد وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من المجلد قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه ستة وعشرين سطر، والمجلد كله فيه سبعة وعشرين مدخل، والناقص في القايمة ملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة مع مشروع المصدر وملف الصفحة وملف الإعداد وسكريبت التوليد وملف البصمات، وخد نسخة قبل أي تشغيل.

2. شغل سكريبت التوليد، وسجل سطر النجاح، وقارن البصمات بالنسخة الأصلية.

3. سجل من تجربة التصدير المهجور حجم حالة تصدير واحد وحجم حالة تصديرين، والفرق بينهم بالبايت.

4. سجل من تجربة الملف اللي بيجمع التصديرات حجم الناتج، وهل التصدير غير المستخدم فضل، وهل الملف التقيل فضل.

5. سجل من تجربة الأثر الجانبي الحجم بحالة أثر وبدونه، وهل الوحدة النضيفة اتشالت.

6. سجل من تجربة النداء النقي الحجم في الحالتين، وهل النداء النقي اتشال والنداء اللي له أثر فضل.

7. سجل من تجربة الكود الميت هل البلوك الميت اتشال، وهل الحجم اتغير، والفرق بين الحالتين.

8. سجل من تجربة التحميل الديناميكي عدد الملفات في الناتج، وهل فيه ملف منفصل، وهل العلامة موجودة في الملف الأساسي.

9. اكتب في ملف التسليم جدول فيه كل تجربة، والسؤال اللي بتجاوب عليه، والسطر اللي بيثبت الحكم.

10. غير سطر في ملف المصدر واشغل البناء تاني، وسجل هل الحجم اتغير، وبعدها رجع الملف زي ما كان.

11. أعد التوليد مرة تانية، وقارن البصمات بالنسخة الأصلية، وسجل هل كل الملفات رجعت زي ما كانت.

12. راجع الجدول على الدرس، واللي مش مقاس سجله على إنه مش مقاس.

## ex_barrel.mjs

```
import { buildEntry, clean } from './tools/build-entry.mjs';

const r = buildEntry('barrel', "import { add } from './barrel.js';\nconsole.log(add(4, 5));\n");

console.log('bytes', r.bytes);
console.log('sub kept', r.js.includes('sub-marker'));
console.log('pad kept', r.js.includes('pad-marker'));
console.log('heavy kept', r.js.includes('heavy-marker'));
console.log('one function only', r.js.split('function').length - 1);
clean(r.dir);
```

## ex_barrel.out

```
bytes 66
sub kept false
pad kept false
heavy kept false
one function only 1
```

## ex_dead.mjs

```
import { buildEntry, clean } from './tools/build-entry.mjs';

const withDead = buildEntry('deadon', "if (false) { console.log('dead-marker'); }\nconst n = 0;\nif (n) { console.log('zero-marker'); }\nconsole.log('entry-dead');\n");
const plain = buildEntry('deadoff', "console.log('entry-dead');\n");

console.log('dead block removed', !withDead.js.includes('dead-marker'));
console.log('zero block removed', !withDead.js.includes('zero-marker'));
console.log('bytes with dead code', withDead.bytes);
console.log('bytes plain', plain.bytes);
console.log('same bytes', withDead.bytes === plain.bytes);
clean(withDead.dir); clean(plain.dir);
```

## ex_dead.out

```
dead block removed true
zero block removed true
bytes with dead code 26
bytes plain 26
same bytes true
```

## ex_dynamic.mjs

```
import { buildEntry, clean } from './tools/build-entry.mjs';
import fs from 'node:fs';

const r = buildEntry('dynamic', "const m = await import('./lazy.js');\nconsole.log('entry-dynamic', m.lazyLoad());\n");
const files = fs.readdirSync(r.dir);
const lazy = files.find((f) => f !== 'bundle.js' && f.endsWith('.js'));
const lazyText = lazy ? fs.readFileSync(`${r.dir}/${lazy}`, 'utf8') : '';

console.log('files in output', files.length);
console.log('separate chunk', Boolean(lazy));
console.log('marker in main', r.js.includes('lazy-marker'));
console.log('marker in chunk', lazyText.includes('lazy-marker'));
console.log('chunk bytes', Buffer.byteLength(lazyText));
clean(r.dir);
```

## ex_dynamic.out

```
files in output 2
separate chunk true
marker in main false
marker in chunk true
chunk bytes 55
```

## ex_pure.mjs

```
import { buildEntry, clean } from './tools/build-entry.mjs';

const pure = buildEntry('pure', "import { made } from './pure.js';\nconsole.log('entry-pure');\n");
const impure = buildEntry('impure', "import { made2 } from './impure.js';\nconsole.log('entry-impure');\n");

console.log('pure call dropped', !pure.js.includes('thing-marker'));
console.log('impure call kept', impure.js.includes('impure-marker'));
console.log('bytes pure', pure.bytes);
console.log('bytes impure', impure.bytes);
console.log('difference', impure.bytes - pure.bytes);
clean(pure.dir); clean(impure.dir);
```

## ex_pure.out

```
pure call dropped true
impure call kept true
bytes pure 26
bytes impure 79
difference 53
```

## ex_side.mjs

```
import { buildEntry, clean } from './tools/build-entry.mjs';

const a = buildEntry('sidea', "import './side.js';\nconsole.log('entry-a');\n");
const b = buildEntry('sideb', "import { sideValue } from './side.js';\nconsole.log('entry-b');\n");
const c = buildEntry('sidec', "import { sub } from './lib/math.js';\nconsole.log('entry-c');\n");

console.log('side effect import kept', a.js.includes('side-marker'));
console.log('unused export keeps effect', b.js.includes('side-marker'));
console.log('pure module dropped', !c.js.includes('sub-marker'));
console.log('bytes with effect', a.bytes);
console.log('bytes without effect', c.bytes);
clean(a.dir); clean(b.dir); clean(c.dir);
```

## ex_side.out

```
side effect import kept true
unused export keeps effect true
pure module dropped true
bytes with effect 50
bytes without effect 23
```

## ex_unused.mjs

```
import { buildEntry, clean } from './tools/build-entry.mjs';

const one = buildEntry('one', "import { add } from './lib/math.js';\nconsole.log(add(1, 2));\n");
const both = buildEntry('both', "import { add, sub } from './lib/math.js';\nconsole.log(add(1, 2), sub(3, 1));\n");

console.log('bytes one export', one.bytes);
console.log('bytes two exports', both.bytes);
console.log('difference', both.bytes - one.bytes);
console.log('sub marker in one', one.js.includes('sub-marker'));
console.log('sub marker in both', both.js.includes('sub-marker'));
clean(one.dir); clean(both.dir);
```

## ex_unused.out

```
bytes one export 66
bytes two exports 119
difference 53
sub marker in one false
sub marker in both true
```

## index.html

```
<!doctype html>
<html lang="ar"><head><meta charset="utf-8"><title>shake</title></head>
<body><p id="out">…</p><script type="module" src="/src/main.js"></script></body></html>
```

## package.json

```
{"name":"shake-demo","private":true,"type":"module","version":"1.0.0","scripts":{"build":"vite build"},"dependencies":{"vite":"^8.4.1"}}
```

## regen.sh

```
#!/bin/sh
set -e
if [ ! -d node_modules ]; then npm install; fi
for e in ex_unused ex_barrel ex_side ex_pure ex_dead ex_dynamic; do
  node "$e.mjs" > "$e.out"
done
rm -rf dist dist-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
```

## sha256sums.txt

```
e1e3caf8a809e291656419e42b0f8698915b45f7f1a9d093e42f68eb32dfffef  ./ex_barrel.mjs
cadb14b2693743c6e5d2b7fc839820bf639bc6e1acf2cbcac2accdbc2043bf5a  ./ex_barrel.out
0274e1ca1439905711de1d944fc51aeaa2b2f5600af53f0db2a87f75b3c629a3  ./ex_dead.mjs
33800e9ed65f57a9ab374d4698096be2160757434917059638175e8337765784  ./ex_dead.out
5a026ce118e834721223b1558863c45a84cac96e05caeda67562f7086a3feb6b  ./ex_dynamic.mjs
49763947944e10c221010713ef8b026bed734b788baa9dba076d784742493355  ./ex_dynamic.out
46fb9e9d795b0148d89d2b38f086e8c5917db351da8e17ec3b9b771eb1c519d4  ./ex_pure.mjs
eb16f6c7a6ab9e202474c635cf998a632380303093e8ab5a8cc29c589815ae02  ./ex_pure.out
9ebed80ddac23880ba205fed90cae9fa705ca1a1c0a3c49307c527d39b5b25da  ./ex_side.mjs
4e2bc0b2d193630b4e72a397aa05ec0a4092900026b715669d27cf9de93c5bfc  ./ex_side.out
207472a1d3380efa1ab8f9839357d1dd9fad921d34d8f93855d9242a95431bad  ./ex_unused.mjs
e02d45028097eb5c80f479f488af9500329645fbba23ca933c5c7409d14cfb50  ./ex_unused.out
d1eadcc6a3a523dbce87d27884a6428b69223979067e7be0458938778568f8fe  ./index.html
8ea689b232702148f0c47f6e477078b8b3f282d5cf85437dbee2238e32ea340b  ./package.json
b181e9116fa6d6284247ac9af8f88b925ec5438b9249e6879595eeb512c04194  ./regen.sh
d7b52b4b74a877ba3e169199c2ee17316cc006ff1a59012ca25d5fa2cf5406c1  ./src/barrel.js
fcdc4af59ea34bb617e0eb6b2c5761f626fe4ccaaf2b4f4aa8d2f3db678e6d0a  ./src/impure.js
122a8fe48b82eaf230744c9c8a1a49ceedf48d62cb749c6d54acd5855b66966a  ./src/lazy.js
ae38918dc1dada8e7e19d85e27847d1ef518dc57fe215c939675fb0f3d09629a  ./src/lib/format.js
0a2d34e44b8a2f22ad3581cc772fde587ef9d010cf3d7ecd3292bfd6e50bd6e1  ./src/lib/heavy.js
1e5f1528ad5a487c2621cf0affa7d5976604780979b8eff3b615e757a897e3b9  ./src/lib/math.js
a988c1a4bab8212bee8d95d0db4583ea95cff8539400cf7b1f28d5e299fcfb26  ./src/main.js
8532a29c511db40d396122be3f96abdac9c7a13f8af870f02d751bc7bb038f83  ./src/pure.js
0e937b136d6ee608dbb1e1772de88b0b285983484c9a1db76214f7387bacc6a0  ./src/side.js
2a37e58cd7bb3c13d76e7032c71257b359e94d80dc5fc44b4fa9e9ef0c6b2ad6  ./tools/build-entry.mjs
2efd28dc166e65a0c0298119048e43489f89b8c417bb5a5160645a0833aa06a5  ./vite.config.js
```

## src/barrel.js

```
export * from './lib/math.js';
export * from './lib/format.js';
export * from './lib/heavy.js';
```

## src/impure.js

```
class Thing2 {
  constructor() {
    this.tag = 'impure-marker';
  }
}

export const made2 = new Thing2();
```

## src/lazy.js

```
export function lazyLoad() {
  return 'lazy-marker';
}
```

## src/lib/format.js

```
export function pad(text, width) {
  if (text === 'pad-marker') return '';
  return text.padStart(width, '0');
}

export function wide(text) {
  if (text === 'wide-marker') return '';
  return `<<${text}>>`;
}
```

## src/lib/heavy.js

```
export function heavy(list) {
  if (list === 'heavy-marker') return 0;
  let total = 0;
  for (const item of list) {
    if (item > 0) {
      total += item * 2;
    } else {
      total -= item;
    }
  }
  return total;
}

export function heavyReport(list) {
  if (list === 'heavy-report-marker') return '';
  const rows = [];
  for (const item of list) {
    rows.push(`${item}:${heavy([item])}`);
  }
  return rows.join('|');
}
```

## src/lib/math.js

```
export function add(a, b) {
  if (a === 'add-marker') return 0;
  return a + b;
}

export function sub(a, b) {
  if (a === 'sub-marker') return 0;
  return a - b;
}
```

## src/main.js

```
import { add } from './lib/math.js';
import { pad } from './lib/format.js';

document.querySelector('#out').textContent = pad(String(add(2, 3)), 4);
```

## src/pure.js

```
class Thing {
  constructor() {
    this.tag = 'thing-marker';
  }
}

export const made = /*#__PURE__*/ new Thing();
```

## src/side.js

```
console.log('side-marker');

export const sideValue = 'side-value';
```

## tools/build-entry.mjs

```
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';

export function buildEntry(name, source) {
  const entry = `src/exp-${name}.js`;
  const cfg = `exp-${name}.config.mjs`;
  const out = `dist-${name}`;
  fs.writeFileSync(entry, source);
  fs.writeFileSync(cfg, `export default { build: { outDir: '${out}', sourcemap: false, rollupOptions: { input: '${entry}', output: { entryFileNames: 'bundle.js', chunkFileNames: 'chunk-[name].js' } } } };\n`);
  fs.rmSync(out, { recursive: true, force: true });
  const r = spawnSync('node_modules/.bin/vite', ['build', '--config', cfg], { encoding: 'utf8' });
  if (r.status !== 0) throw new Error(r.stderr || r.stdout);
  const js = fs.readFileSync(`${out}/bundle.js`, 'utf8');
  fs.rmSync(entry); fs.rmSync(cfg);
  return { js, dir: out, bytes: Buffer.byteLength(js) };
}

export function clean(dir) {
  fs.rmSync(dir, { recursive: true, force: true });
}
```

## vite.config.js

```
import { defineConfig } from 'vite';

export default defineConfig({
  build: { outDir: 'dist', sourcemap: true },
});
```
