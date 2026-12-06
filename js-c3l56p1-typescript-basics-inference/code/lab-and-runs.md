# الدرس ٥٦ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في المشروع مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء الأول متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب وست ملفات ناتج: تجربة للاستنتاج، وتجربة للباراميتر، وتجربة للفحص الصارم، وتجربة لملف جافاسكريبت، وتجربة للإخراج، وتجربة للتحويل. ومعاهم ملف الحزم وسكريبت توليد وأداة التشغيل وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من المجلد قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه ستاشر سطر، والمجلد كله فيه سبعتاشر مدخل، والناقص في القايمة ملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة مع ملف الحزم وسكريبت التوليد وأداة التشغيل وملف البصمات، وخد نسخة قبل أي تشغيل.

2. شغل سكريبت التوليد، وسجل سطر النجاح، وقارن البصمات بالنسخة الأصلية.

3. سجل من تجربة الاستنتاج عدد الأخطاء في حالة المتغير وعددها في حالة الثابت، وهل التشغيل نجح في الحالة الأولى.

4. سجل من تجربة الباراميتر العدد في الحالتين، وهل الرسالة قالت إن النوع ضمني.

5. سجل من تجربة الفحص الصارم العدد في الحالتين، وهل الرسالة ذكرت القيمة الفاضية.

6. سجل من تجربة ملف جافاسكريبت العدد مع الفحص مقفول والعدد مع الفحص شغال.

7. سجل من تجربة الإخراج حجم المصدر وحجم الناتج، وهل نص الأنواع ظهر في الناتج.

8. سجل من تجربة التحويل العدد قبل وبعد، وحجم الملف الناتج بعد التحويل.

9. اكتب في ملف التسليم جدول فيه كل تجربة، والسؤال اللي بتجاوب عليه، والسطر اللي بيثبت الحكم.

10. غير نوع واحد في ملف تجربة الاستنتاج من نوع عام لنوع حرفي، وسجل العدد، وبعدها رجع الملف زي ما كان.

11. أعد التوليد مرة تانية، وقارن البصمات بالنسخة الأصلية، وسجل هل كل الملفات رجعت زي ما كانت.

12. راجع الجدول على الدرس، واللي مش مقاس سجله على إنه مش مقاس.

## ex_any.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const src = { 'main.ts': "function twice(x) {\n  return x + x;\n}\nconsole.log(twice(2));\n" };
const off = runTsc('anyoff', src, { compilerOptions: { noImplicitAny: false } });
const on = runTsc('anyon', src, { compilerOptions: { noImplicitAny: true } });
console.log('errors without implicit any check', off.errors);
console.log('errors with implicit any check', on.errors);
console.log('message has parameter', on.out.includes('implicitly has an'));
clean(off.dir); clean(on.dir);
```

## ex_any.out

```
errors without implicit any check 0
errors with implicit any check 1
message has parameter true
```

## ex_convert.mjs

```
import { runTsc, clean, bytes } from './tools/tsrun.mjs';
import fs from 'node:fs';
const before = { 'main.js': "function area(width, height) {\n  return width * height;\n}\nconst size = area('3', 4);\nconsole.log(size);\n" };
const after = { 'main.ts': "function area(width: number, height: number): number {\n  return width * height;\n}\nconst size: number = area(3, 4);\nconsole.log(size);\n" };
const a = runTsc('convbefore', before, { compilerOptions: { allowJs: true, checkJs: true, noEmit: false, outDir: 'out' } });
const b = runTsc('convafter', after, { compilerOptions: { noEmit: false, outDir: 'out' } });
console.log('errors before', a.errors);
console.log('errors after', b.errors);
console.log('emitted bytes after', bytes('exp-convafter/out/main.js'));
console.log('emitted has annotation', fs.readFileSync('exp-convafter/out/main.js', 'utf8').includes(': number'));
clean(a.dir); clean(b.dir);
```

## ex_convert.out

```
errors before 2
errors after 0
emitted bytes after 118
emitted has annotation false
```

## ex_emit.mjs

```
import { runTsc, clean, bytes } from './tools/tsrun.mjs';
import fs from 'node:fs';
const src = "type Item = { id: number; label: string };\nconst item: Item = { id: 1, label: 'one' };\nexport function show(value: Item): string {\n  return value.id + ':' + value.label;\n}\nconsole.log(show(item));\n";
const r = runTsc('emit', { 'main.ts': src }, { compilerOptions: { noEmit: false, outDir: 'out' } });
const out = fs.readFileSync(`exp-emit/out/main.js`, 'utf8');
console.log('errors', r.errors);
console.log('source bytes', Buffer.byteLength(src));
console.log('emitted bytes', Buffer.byteLength(out));
console.log('annotation kept', out.includes(': Item'));
console.log('type keyword kept', out.includes('type Item'));
clean(r.dir);
```

## ex_emit.out

```
errors 0
source bytes 197
emitted bytes 136
annotation kept false
type keyword kept false
```

## ex_infer.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const a = runTsc('inflet', { 'main.ts': "export {};\nlet status = 'open';\nstatus = 'closed';\nconsole.log(status);\n" });
const b = runTsc('infconst', { 'main.ts': "export {};\nconst status = 'open';\nconst copy: 'closed' = status;\nconsole.log(copy);\n" });
console.log('let errors', a.errors);
console.log('const errors', b.errors);
console.log('let exit', a.code);
clean(a.dir); clean(b.dir);
```

## ex_infer.out

```
let errors 0
const errors 1
let exit 0
```

## ex_js.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const files = {
  'util.js': "export function add(a, b) {\n  return a + b;\n}\n",
  'main.ts': "import { add } from './util.js';\nconst total: number = add(1, 2);\nconsole.log(total);\n",
};
const off = runTsc('jsoff', files, { compilerOptions: { allowJs: true, checkJs: false } });
const on = runTsc('json', files, { compilerOptions: { allowJs: true, checkJs: true } });
console.log('errors checkJs off', off.errors);
console.log('errors checkJs on', on.errors);
console.log('message has implicit', on.out.includes('implicitly has an'));
clean(off.dir); clean(on.dir);
```

## ex_js.out

```
errors checkJs off 0
errors checkJs on 2
message has implicit true
```

## ex_strict.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const src = { 'main.ts': "let title: string = null;\nconsole.log(title);\n" };
const off = runTsc('strictoff', src, { compilerOptions: { strictNullChecks: false } });
const on = runTsc('stricton', src, { compilerOptions: { strictNullChecks: true } });
console.log('errors without null check', off.errors);
console.log('errors with null check', on.errors);
console.log('message has null', on.out.includes('null'));
clean(off.dir); clean(on.dir);
```

## ex_strict.out

```
errors without null check 0
errors with null check 1
message has null true
```

## package-lock.json

```
{
  "name": "ts-demo",
  "version": "1.0.0",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "ts-demo",
      "version": "1.0.0",
      "devDependencies": {
        "typescript": "^5.6.0"
      }
    },
    "node_modules/typescript": {
      "version": "5.9.3",
      "resolved": "https://registry.npmjs.org/typescript/-/typescript-5.9.3.tgz",
      "integrity": "sha512-jl1vZzPDinLr9eUt3J/t7V6FgNEw9QjvBPdysz9KfQDD41fQrC2Y4vKQdiaUpFT4bXlb1RHhLpp8wtm6M5TgSw==",
      "dev": true,
      "license": "Apache-2.0",
      "bin": {
        "tsc": "bin/tsc",
        "tsserver": "bin/tsserver"
      },
      "engines": {
        "node": ">=14.17"
      }
    }
  }
}
```

## package.json

```
{"name":"ts-demo","private":true,"type":"module","version":"1.0.0","scripts":{"build":"tsc"},"devDependencies":{"typescript":"^5.6.0"}}
```

## regen.sh

```
#!/bin/sh
set -e
if [ ! -d node_modules ]; then npm install; fi
for e in ex_infer ex_any ex_strict ex_js ex_emit ex_convert; do
  node "$e.mjs" > "$e.out"
done
rm -rf exp-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
```

## sha256sums.txt

```
f786169b26c098be4fb5ba0c3adb2b9f464ef054d859fac061c1de382a9bd26e  ./ex_any.mjs
ebb1233691a2fd42d85150d4addeadeaa876a87ddcf522c48c3b2cf0107db5e6  ./ex_any.out
00a3b9eda0269b9fd5ce58da06f1bb45f0928215437b053d144612e6e41d4203  ./ex_convert.mjs
247d195385482e3e0e51c13d34ec34fe6b727faa5a899d3cfbab615a8472142a  ./ex_convert.out
193b600f406068cc12232971f97218c7cdbd64ba20c5e81ef93c68eb33d41ccc  ./ex_emit.mjs
e543c6636dc2f9a0c8a675b63856499c1a286f057aea82d29b28af40b425077c  ./ex_emit.out
8783ce171a7980642edd2559088b34e74dfa10c4043455a72abb0a1ec18970ec  ./ex_infer.mjs
7b7512c78a741c0d2a1a126c19146a048a1c1a2e8cdbc41f9af2f5d6078d0fd8  ./ex_infer.out
820cddd5fdc8b76d2930692bd7cd43a3e7fffa647e9c482b03a76cfa323dadce  ./ex_js.mjs
296da53656cd2acccbfefbb7a5bd510912cb48a6f7f40653f7435a88a115de8d  ./ex_js.out
e22bf24ef74a66957641d5e7cb848853318bd2202af12785063d4929f0689a48  ./ex_strict.mjs
634df850a8621d5c3e66c3d11701c626194283967f703d17e5ce50dd81759883  ./ex_strict.out
ae4bbf13084b3cbea685d1605e5782f8d9d79582e3fff29300f2fe83972ac065  ./package-lock.json
6e05ea682feadf7785f075859a17cf9f595009f9e132caefbb3b0501e85e946f  ./package.json
794dec84b1dfc2e25c71d38dfe82a1ddd593dd6f630906b42a54c96451737c09  ./regen.sh
a284c7d633c8010987a6fd0655185837d66cd9f9aeb69d9679e02b8305fc1d27  ./tools/tsrun.mjs
```

## tools/tsrun.mjs

```
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';

export function runTsc(name, files, opts = {}) {
  const dir = `exp-${name}`;
  fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(dir, { recursive: true });
  for (const [f, src] of Object.entries(files)) {
    const parts = f.split('/');
    if (parts.length > 1) fs.mkdirSync(`${dir}/${parts.slice(0, -1).join('/')}`, { recursive: true });
    fs.writeFileSync(`${dir}/${f}`, src);
  }
  const co = Object.assign({ strict: true, target: 'ES2022', module: 'ESNext', moduleResolution: 'bundler', noEmit: true, skipLibCheck: true }, opts.compilerOptions || {});
  fs.writeFileSync(`${dir}/tsconfig.json`, JSON.stringify({ compilerOptions: co, include: ['**/*.ts', '**/*.js'] }, null, 2));
  const r = spawnSync('node_modules/.bin/tsc', ['-p', dir], { encoding: 'utf8' });
  const out = (r.stdout || '') + (r.stderr || '');
  return { errors: (out.match(/error TS/g) || []).length, out, code: r.status, dir };
}
export function clean(dir) { fs.rmSync(dir, { recursive: true, force: true }); }
export function bytes(p) { return fs.statSync(p).size; }
```
