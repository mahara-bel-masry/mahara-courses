# الدرس ٥٥ الجزء التاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في المشروع مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء التاني متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب وست ملفات ناتج: تجربة للحجم الخام والضغط، وتجربة لتقرير الأجزاء، وتجربة للتقسيم، وتجربة للاعتمادية، وتجربة للتصغير، وتجربة للمقارنة. ومعاهم مشروع المصدر وملف الصفحة وملف الإعداد وسكريبت توليد وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من المجلد قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه ستة وعشرين سطر، والمجلد كله فيه سبعة وعشرين مدخل، والناقص في القايمة ملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة مع مشروع المصدر وملف الصفحة وملف الإعداد وسكريبت التوليد وملف البصمات، وخد نسخة قبل أي تشغيل.

2. شغل سكريبت التوليد، وسجل سطر النجاح، وقارن البصمات بالنسخة الأصلية.

3. سجل من تجربة الحجم الخام الحجم الخام وجي زيب وبروتلي، والنسبة بين جي زيب والخام.

4. سجل من تجربة التقرير عدد المداخل في التقرير، وحجم الملف الأساسي، وهل الملف الأساسي موجود في التقرير.

5. سجل من تجربة التقسيم عدد الملفات في الحالتين، وحجم الملف الأساسي في كل حالة، والمجموع في الحالة التانية.

6. سجل من تجربة الاعتمادية حجم حالة الدالة الواحدة، والزيادة في الحالة التانية، وهل العلامة ظهرت في الناتج.

7. سجل من تجربة التصغير حجم الحالتين، والزيادة في المية، وحجم جي زيب في الحالتين.

8. سجل من تجربة المقارنة حجم قبل وبعد، والفرق في الخام والفرق في الضغط، وهل البناءين طلعوا بنفس الحجم.

9. اكتب في ملف التسليم جدول فيه كل تجربة، والسؤال اللي بتجاوب عليه، والسطر اللي بيثبت الحكم.

10. غير إعداد واحد بس في تجربة التصغير، وسجل الفرق، وبعدها رجع الإعداد زي ما كان.

11. أعد التوليد مرة تانية، وقارن البصمات بالنسخة الأصلية، وسجل هل كل الملفات رجعت زي ما كانت.

12. راجع الجدول على الدرس، واللي مش مقاس سجله على إنه مش مقاس.

## ex_chunks.mjs

```
import fs from 'node:fs';
import { buildEntry, clean } from './tools/build2.mjs';
const stat = "import { heavy } from './lib/heavy.js';\nconsole.log(heavy([1, 2]));\n";
const dyn = "import('./lib/heavy.js').then((m) => console.log(m.heavy([1, 2])));\n";
const a = buildEntry('static', stat);
const b = buildEntry('dynamic', dyn);
console.log('static chunks', a.chunks.length);
console.log('dynamic chunks', b.chunks.length);
console.log('static main bytes', a.bytes);
console.log('dynamic main bytes', b.bytes);
console.log('dynamic total bytes', b.chunks.reduce((s, f) => s + fs.statSync(b.dir + '/' + f).size, 0));
function require0(f) { return '' + (globalThis.__x || '') ; }
clean(a.dir); clean(b.dir);
```

## ex_chunks.out

```
static chunks 1
dynamic chunks 2
static main bytes 115
dynamic main bytes 1774
dynamic total bytes 1886
```

## ex_compare.mjs

```
import { buildEntry, clean } from './tools/build2.mjs';
const before = "import { add } from './lib/math.js';\nimport { heavy } from './lib/heavy.js';\nconsole.log(add(1, 2), heavy([4, 5]));\n";
const after = "import { add } from './lib/math.js';\nconsole.log(add(1, 2));\n";
const a = buildEntry('cmpbefore', before);
const b = buildEntry('cmpafter', after);
const a2 = buildEntry('cmpbefore2', before);
console.log('before bytes', a.bytes);
console.log('after bytes', b.bytes);
console.log('difference', a.bytes - b.bytes);
console.log('before gzip', a.gzip);
console.log('after gzip', b.gzip);
console.log('gzip difference', a.gzip - b.gzip);
console.log('same build twice', a.bytes === a2.bytes);
clean(a.dir); clean(b.dir); clean(a2.dir);
```

## ex_compare.out

```
before bytes 168
after bytes 66
difference 102
before gzip 148
after gzip 86
gzip difference 62
same build twice true
```

## ex_dep.mjs

```
import { buildEntry, clean } from './tools/build2.mjs';
const one = "import { heavy } from './lib/heavy.js';\nconsole.log(heavy([1]));\n";
const all = "import * as lib from './lib/heavy.js';\nconsole.log(lib.heavy([1]), lib.heavyReport([1]));\n";
const a = buildEntry('depone', one);
const b = buildEntry('depall', all);
console.log('bytes one function', a.bytes);
console.log('bytes two functions', b.bytes);
console.log('difference', b.bytes - a.bytes);
console.log('report marker in one', a.js.includes('heavy-report-marker'));
console.log('report marker in two', b.js.includes('heavy-report-marker'));
clean(a.dir); clean(b.dir);
```

## ex_dep.out

```
bytes one function 113
bytes two functions 240
difference 127
report marker in one false
report marker in two true
```

## ex_manifest.mjs

```
import { buildEntry, clean } from './tools/build2.mjs';
const src = "import { add } from './lib/math.js';\nconsole.log(add(1, 2));\nimport('./lib/heavy.js').then((m) => console.log(m.heavy([1])));\n";
const b = buildEntry('manifest', src, { manifest: true });
const keys = Object.keys(b.manifest);
console.log('manifest entries', keys.length);
console.log('manifest has bundle', keys.some((k) => b.manifest[k].file === 'bundle.js'));
const sizes = keys.map((k) => [k, b.manifest[k].file]);
console.log('files listed', sizes.length);
console.log('chunk files on disk', b.chunks.length);
console.log('main bytes', b.bytes);
clean(b.dir);
```

## ex_manifest.out

```
manifest entries 2
manifest has bundle true
files listed 2
chunk files on disk 2
main bytes 1836
```

## ex_minify.mjs

```
import { buildEntry, clean } from './tools/build2.mjs';
const src = "import { add } from './lib/math.js';\nimport { pad } from './lib/format.js';\nconsole.log(pad('x', add(1, 2)));\n";
const on = buildEntry('minon', src, { minify: true });
const off = buildEntry('minoff', src, { minify: false });
console.log('bytes minified', on.bytes);
console.log('bytes unminified', off.bytes);
console.log('increase percent', Math.round(((off.bytes - on.bytes) / on.bytes) * 100));
console.log('gzip minified', on.gzip);
console.log('gzip unminified', off.gzip);
clean(on.dir); clean(off.dir);
```

## ex_minify.out

```
bytes minified 134
bytes unminified 272
increase percent 103
gzip minified 121
gzip unminified 189
```

## ex_raw.mjs

```
import { buildEntry, clean } from './tools/build2.mjs';
const b = buildEntry('raw', "import { add } from './lib/math.js';\nimport { heavy } from './lib/heavy.js';\nconsole.log(add(1, 2), heavy([1, 2, 3]));\n");
console.log('bytes raw', b.bytes);
console.log('bytes gzip', b.gzip);
console.log('bytes brotli', b.brotli);
console.log('gzip percent of raw', Math.round((b.gzip / b.bytes) * 100));
clean(b.dir);
```

## ex_raw.out

```
bytes raw 170
bytes gzip 149
bytes brotli 120
gzip percent of raw 88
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
for e in ex_raw ex_manifest ex_chunks ex_minify ex_dep ex_compare; do
  node "$e.mjs" > "$e.out"
done
rm -rf dist dist-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
```

## sha256sums.txt

```
3f9625c105a1e901ced12b1381762440f8a32ebd6bc618c1d775f18d3f05901d  ./ex_chunks.mjs
67050e60dd12457717b61069f17380391079cfeb8fe3f35460c8ecb9cef59945  ./ex_chunks.out
f7ac9b97e5e2e7c37fc544440d01c2f1e2bc69b4ed470f62f90282f750a02230  ./ex_compare.mjs
ec8d730bc791527cd38be9377c0bcf2b38729bd696721c9eb68620150aa3b6a2  ./ex_compare.out
b6e3f687062474f4358ce669dbc7bd065d2d11cc8cfb586a72d8564ec54f1ccc  ./ex_dep.mjs
a91a275ebc60e022e2f49f09e73bbdbfb913fe5a4da38b751b71a898a593a6d3  ./ex_dep.out
61ea179974a28770403a1b27a75877c98a1482d230c4093093e4484e991d576b  ./ex_manifest.mjs
af732fd234dfd28068a86cecc11e917dad096f946743a99c4cd1a82d16922ac8  ./ex_manifest.out
ad4c7d6e0476453a3aaa603235f8098b1d2ba24ac5aec7a084a77c7e7be50d0d  ./ex_minify.mjs
e77545060814dd8efaf64fa7dac2c7648ddfdabcb799efcb785fc2daaae7da8e  ./ex_minify.out
3457d5d4aad31c61953f96634b14719c0af9231788e846effb92518de6480925  ./ex_raw.mjs
7e6ab518e38c91340f4cfd8236af2e77367677cf8c0897c49de3e3721679d233  ./ex_raw.out
d1eadcc6a3a523dbce87d27884a6428b69223979067e7be0458938778568f8fe  ./index.html
8ea689b232702148f0c47f6e477078b8b3f282d5cf85437dbee2238e32ea340b  ./package.json
38b62b35756ba7dfc6e8df7c17790b6467cead2020dfe234bd9b68119c9889a5  ./regen.sh
d7b52b4b74a877ba3e169199c2ee17316cc006ff1a59012ca25d5fa2cf5406c1  ./src/barrel.js
fcdc4af59ea34bb617e0eb6b2c5761f626fe4ccaaf2b4f4aa8d2f3db678e6d0a  ./src/impure.js
122a8fe48b82eaf230744c9c8a1a49ceedf48d62cb749c6d54acd5855b66966a  ./src/lazy.js
ae38918dc1dada8e7e19d85e27847d1ef518dc57fe215c939675fb0f3d09629a  ./src/lib/format.js
0a2d34e44b8a2f22ad3581cc772fde587ef9d010cf3d7ecd3292bfd6e50bd6e1  ./src/lib/heavy.js
1e5f1528ad5a487c2621cf0affa7d5976604780979b8eff3b615e757a897e3b9  ./src/lib/math.js
a988c1a4bab8212bee8d95d0db4583ea95cff8539400cf7b1f28d5e299fcfb26  ./src/main.js
8532a29c511db40d396122be3f96abdac9c7a13f8af870f02d751bc7bb038f83  ./src/pure.js
0e937b136d6ee608dbb1e1772de88b0b285983484c9a1db76214f7387bacc6a0  ./src/side.js
46dfa984304df18c0205c56cd276af41f8c94c80dd895876255cb79bf17d264a  ./tools/build2.mjs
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

## tools/build2.mjs

```
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import zlib from 'node:zlib';

export function buildEntry(name, source, opts = {}) {
  const minify = opts.minify !== false;
  const manifest = opts.manifest === true;
  const entry = `src/exp-${name}.js`;
  const cfg = `exp-${name}.config.mjs`;
  const out = `dist-${name}`;
  fs.writeFileSync(entry, source);
  const b = { outDir: out, sourcemap: false, minify,
    rollupOptions: { input: entry, output: { entryFileNames: 'bundle.js', chunkFileNames: 'chunk-[name].js' } } };
  if (manifest) b.manifest = true;
  fs.writeFileSync(cfg, `export default { build: ${JSON.stringify(b)} };\n`);
  fs.rmSync(out, { recursive: true, force: true });
  const r = spawnSync('node_modules/.bin/vite', ['build', '--config', cfg], { encoding: 'utf8' });
  if (r.status !== 0) throw new Error(r.stderr || r.stdout);
  const js = fs.readFileSync(`${out}/bundle.js`, 'utf8');
  const buf = Buffer.from(js);
  const gz = zlib.gzipSync(buf).length;
  const br = zlib.brotliCompressSync(buf).length;
  const chunks = fs.readdirSync(out).filter((f) => f.endsWith('.js'));
  let man = null;
  const mp = `${out}/.vite/manifest.json`;
  if (fs.existsSync(mp)) man = JSON.parse(fs.readFileSync(mp, 'utf8'));
  fs.rmSync(entry); fs.rmSync(cfg);
  return { js, dir: out, bytes: buf.length, gzip: gz, brotli: br, chunks, manifest: man };
}

export function clean(dir) { fs.rmSync(dir, { recursive: true, force: true }); }
```

## vite.config.js

```
import { defineConfig } from 'vite';

export default defineConfig({
  build: { outDir: 'dist', sourcemap: true },
});
```
