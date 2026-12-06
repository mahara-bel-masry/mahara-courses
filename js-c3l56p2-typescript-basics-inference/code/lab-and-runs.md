# الدرس ٥٦ الجزء التاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في المشروع مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء التاني متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب وست ملفات ناتج: تجربة للشكل، وتجربة للاتحاد، وتجربة للفحص الشامل، وتجربة للاتحاد المميز، وتجربة للقراءة فقط، وتجربة لدالة الفحص. ومعاهم ملف الحزم وسكريبت توليد وأداة التشغيل وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من المجلد قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه ستاشر سطر، والمجلد كله فيه سبعتاشر مدخل، والناقص في القايمة ملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة مع ملف الحزم وسكريبت التوليد وأداة التشغيل وملف البصمات، وخد نسخة قبل أي تشغيل.

2. شغل سكريبت التوليد، وسجل سطر النجاح، وقارن البصمات بالنسخة الأصلية.

3. سجل من تجربة الشكل العدد في الحالة المطابقة والحالة اللي فيها نوع غلط، وهل الرسالة رفضت الإسناد.

4. سجل من تجربة الاتحاد العدد في حالة القراءة من غير فحص، والعدد بعد الفحص.

5. سجل من تجربة الفحص الشامل العدد لما كل الحالات متعالجة، والعدد لما عضو ناقص.

6. سجل من تجربة الاتحاد المميز العدد لما الخاصية المميزة غلط، والعدد لما بقت صح.

7. سجل من تجربة القراءة فقط العدد مع القيد، والعدد من غيره.

8. سجل من تجربة دالة الفحص العدد في الحالتين، وهل الرسالة ذكرت الخاصية المشتركة.

9. اكتب في ملف التسليم جدول فيه كل تجربة، والسؤال اللي بتجاوب عليه، والسطر اللي بيثبت الحكم.

10. أضف عضو جديد للاتحاد في ملف تجربة الفحص الشامل، وسجل العدد، وبعدها رجع الملف زي ما كان.

11. أعد التوليد مرة تانية، وقارن البصمات بالنسخة الأصلية، وسجل هل كل الملفات رجعت زي ما كانت.

12. راجع الجدول على الدرس، واللي مش مقاس سجله على إنه مش مقاس.

## ex_disc.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const files = { 'main.ts': "export {};\ntype Event = { type: 'click'; x: number } | { type: 'key'; code: string };\nconst e: Event = { type: 'click', code: 'a' };\nconsole.log(e);\n" };
const files2 = { 'main.ts': "export {};\ntype Event = { type: 'click'; x: number } | { type: 'key'; code: string };\nconst e: Event = { type: 'click', x: 4 };\nconsole.log(e);\n" };
const a = runTsc('discbad', files);
const b = runTsc('discgood', files2);
console.log('errors wrong member', a.errors);
console.log('errors right member', b.errors);
clean(a.dir); clean(b.dir);
```

## ex_disc.out

```
errors wrong member 1
errors right member 0
```

## ex_exhaust.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const head = "export {};\ntype Level = 'low' | 'mid' | 'high';\nfunction label(level: Level): string {\n  switch (level) {\n    case 'low': return 'l';\n    case 'mid': return 'm';\n";
const full = { 'main.ts': head + "    case 'high': return 'h';\n  }\n}\nconsole.log(label('low'));\n" };
const part = { 'main.ts': head + "  }\n}\nconsole.log(label('low'));\n" };
const a = runTsc('exfull', full);
const b = runTsc('expart', part);
console.log('errors all cases', a.errors);
console.log('errors missing case', b.errors);
console.log('message has undefined', b.out.includes('undefined'));
clean(a.dir); clean(b.dir);
```

## ex_exhaust.out

```
errors all cases 0
errors missing case 1
message has undefined true
```

## ex_guard.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const guard = "export {};\ntype Input = string | string[];\nfunction isList(v: Input): v is string[] {\n  return Array.isArray(v);\n}\nfunction upperAll(v: Input) {\n  if (isList(v)) return v.map((s) => s.toUpperCase());\n  return [v.toUpperCase()];\n}\nconsole.log(upperAll('a'));\n";
const noguard = "export {};\ntype Input = string | string[];\nfunction upperAll(v: Input) {\n  return v.map((s) => s.toUpperCase());\n}\nconsole.log(upperAll('a'));\n";
const a = runTsc('guardyes', { 'main.ts': guard });
const b = runTsc('guardno', { 'main.ts': noguard });
console.log('errors with guard', a.errors);
console.log('errors without guard', b.errors);
console.log('message has map', b.out.includes('map'));
clean(a.dir); clean(b.dir);
```

## ex_guard.out

```
errors with guard 0
errors without guard 2
message has map true
```

## ex_iface.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const base = "export interface User {\n  id: number;\n  name: string;\n}\n";
const good = { 'types.ts': base, 'main.ts': "import type { User } from './types.js';\nconst u: User = { id: 1, name: 'sara' };\nconsole.log(u.id);\n" };
const bad = { 'types.ts': base, 'main.ts': "import type { User } from './types.js';\nconst u: User = { id: '1', name: 'sara' };\nconsole.log(u.id);\n" };
const a = runTsc('ifgood', good);
const b = runTsc('ifbad', bad);
console.log('errors correct shape', a.errors);
console.log('errors wrong type', b.errors);
console.log('message has not assignable', b.out.includes('not assignable'));
clean(a.dir); clean(b.dir);
```

## ex_iface.out

```
errors correct shape 0
errors wrong type 1
message has not assignable true
```

## ex_readonly.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const ro = { 'main.ts': "export {};\nconst ids: readonly number[] = [1, 2];\nids.push(3);\nconsole.log(ids.length);\n" };
const rw = { 'main.ts': "export {};\nconst ids: number[] = [1, 2];\nids.push(3);\nconsole.log(ids.length);\n" };
const a = runTsc('roerr', ro);
const b = runTsc('rwok', rw);
console.log('errors readonly push', a.errors);
console.log('errors plain push', b.errors);
clean(a.dir); clean(b.dir);
```

## ex_readonly.out

```
errors readonly push 1
errors plain push 0
```

## ex_union.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const files = { 'main.ts': "export {};\nfunction area(shape: { kind: 'circle'; r: number } | { kind: 'box'; w: number }) {\n  return shape.r;\n}\nconsole.log(area({ kind: 'circle', r: 2 }));\n" };
const files2 = { 'main.ts': "export {};\nfunction area(shape: { kind: 'circle'; r: number } | { kind: 'box'; w: number }) {\n  if (shape.kind === 'circle') return shape.r;\n  return shape.w;\n}\nconsole.log(area({ kind: 'box', w: 2 }));\n" };
const a = runTsc('unionno', files);
const b = runTsc('unionyes', files2);
console.log('errors without narrowing', a.errors);
console.log('errors with narrowing', b.errors);
clean(a.dir); clean(b.dir);
```

## ex_union.out

```
errors without narrowing 1
errors with narrowing 0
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
for e in ex_iface ex_union ex_exhaust ex_disc ex_readonly ex_guard; do
  node "$e.mjs" > "$e.out"
done
rm -rf exp-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
```

## sha256sums.txt

```
c983d737357d409c150970075ec4ed713b45cd486077a9bd62ef6c9690878eb0  ./ex_disc.mjs
fba343ad61e49d0b2199a3effff40c80d4c889522d3630252712952ca1683bc6  ./ex_disc.out
838db28c2e7df602e333b972e73c03d736bf47bbbc76916942fb8fb1dc50a298  ./ex_exhaust.mjs
d97a81b5dbd80ef659e47b4bdf362284aa9173415c26ec41bf12d2540043d03a  ./ex_exhaust.out
63c66c47d64e9c84d47e966e437a8507d487395271fe435957abf9a1776dbce3  ./ex_guard.mjs
3e01fc01fc94c877f572d4c4db978d2f4e6537c103efd288b4e27b9dc86f8e5f  ./ex_guard.out
92332b77de29d72ff280052ba644ab310b6ee1c963637334c8146a45d9ebbc11  ./ex_iface.mjs
8dcbd5ec9c9504253757210d4cdfbfdc52daf1e7990d0faa8cb3665d43494a0b  ./ex_iface.out
ec37541f36195e69e736aed171d96673fdd24a537c10dd7f15c51e1839319d76  ./ex_readonly.mjs
a96504ec1727462bc5533b787186683e0587356cc75cf23d6822b7ca4d0e3649  ./ex_readonly.out
2f5a76cd99df9753c7d4da0b3cc80dea5f9df3570cf8e709eabb80c73c69a5f4  ./ex_union.mjs
12f31e1ce3a94ed8289ddc3cadab65c22c2ea2bf2617911376c7a69ab5d559b5  ./ex_union.out
ae4bbf13084b3cbea685d1605e5782f8d9d79582e3fff29300f2fe83972ac065  ./package-lock.json
6e05ea682feadf7785f075859a17cf9f595009f9e132caefbb3b0501e85e946f  ./package.json
cf5499d9bfdf63359de52e30e585044983f13c2da50e6bac8cad19d5f8e38154  ./regen.sh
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
