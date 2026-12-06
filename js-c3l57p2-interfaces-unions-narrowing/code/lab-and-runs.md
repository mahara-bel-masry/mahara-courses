# الدرس ٥٧ الجزء التاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في المشروع مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء التاني متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب وست ملفات ناتج: تجربة للخاصية المقفولة، وتجربة لدالة الفحص، وتجربة لجدول الحالات، وتجربة للواجهة الموسعة، وتجربة للجدول على الأعضاء، وتجربة للتحويل. ومعاهم ملف الحزم وسكريبت توليد وأداة التشغيل وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من المجلد قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه ستاشر سطر، والمجلد كله فيه سبعتاشر مدخل، والناقص في القايمة ملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة مع ملف الحزم وسكريبت التوليد وأداة التشغيل وملف البصمات، وخد نسخة قبل أي تشغيل.

2. شغل سكريبت التوليد، وسجل سطر النجاح، وقارن البصمات بالنسخة الأصلية.

3. سجل من تجربة الخاصية المقفولة العدد من غير القفل، والعدد مع القفل، وهل الرسالة ذكرت إن الخاصية للقراءة بس.

4. سجل من تجربة دالة الفحص العدد مع وصف النوع المرتجع، والعدد بقرار عادي.

5. سجل من تجربة جدول الحالات العدد لما كل الأحداث متعالجة، والعدد لما حدث ناقص، وهل الرسالة ذكرت نوع نيفر.

6. سجل من تجربة الواجهة الموسعة العدد مع الحقل الغائب، والعدد مع الكائن الكامل.

7. سجل من تجربة الجدول على الأعضاء العدد مع المفتاح الغائب، والعدد مع المفاتيح كلها.

8. سجل من تجربة التحويل العدد في التلات حالات: تحويل مباشر، وإرجاع من غير تحقق، وتحقق بشرط.

9. اكتب في ملف التسليم جدول فيه كل تجربة، والسؤال اللي بتجاوب عليه، والسطر اللي بيثبت الحكم.

10. أضف حدث جديد لجدول الحالات في ملف تجربة جدول الحالات، وسجل العدد، وبعدها رجع الملف زي ما كان.

11. أعد التوليد مرة تانية، وقارن البصمات بالنسخة الأصلية، وسجل هل كل الملفات رجعت زي ما كانت.

12. راجع الجدول على الدرس، واللي مش مقاس سجله على إنه مش مقاس.

## ex_extend.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const head = "export {};\ninterface Base { id: string }\ninterface User extends Base { name: string }\n";
const a = runTsc('extshort', { 'main.ts': head + "const u: User = { id: '1' };\nconsole.log(u.id);\n" });
const b = runTsc('extfull', { 'main.ts': head + "const u: User = { id: '1', name: 'a' };\nconsole.log(u.id);\n" });
console.log('errors missing field', a.errors);
console.log('errors complete object', b.errors);
console.log('message has name', a.out.includes('name'));
clean(a.dir); clean(b.dir);
```

## ex_extend.out

```
errors missing field 1
errors complete object 0
message has name true
```

## ex_parse.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const head = "export {};\ntype Role = 'admin' | 'editor' | 'viewer';\nfunction parseRole(s: string): Role {\n";
const cast = { 'main.ts': head + "  return s as Role;\n}\nconsole.log(parseRole('admin'));\n" };
const check = { 'main.ts': head + "  if (s === 'admin' || s === 'editor' || s === 'viewer') return s;\n  throw new Error('bad role');\n}\nconsole.log(parseRole('admin'));\n" };
const a = runTsc('parseok', cast);
const b = runTsc('parsebad', { 'main.ts': head + "  return s;\n}\nconsole.log(parseRole('admin'));\n" });
const c = runTsc('parsefull', check);
console.log('errors cast', a.errors);
console.log('errors unchecked return', b.errors);
console.log('errors validated', c.errors);
clean(a.dir); clean(b.dir); clean(c.dir);
```

## ex_parse.out

```
errors cast 0
errors unchecked return 1
errors validated 0
```

## ex_predicate.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const head = "export {};\ntype Shape = { kind: 'circle'; r: number } | { kind: 'square'; s: number };\n";
const withPred = head + "function isCircle(v: Shape): v is { kind: 'circle'; r: number } {\n  return v.kind === 'circle';\n}\nconst list: Shape[] = [{ kind: 'circle', r: 1 }];\nfor (const v of list) {\n  if (isCircle(v)) console.log(v.r * 2);\n}\n";
const plain = head + "function isCircle(v: Shape): boolean {\n  return v.kind === 'circle';\n}\nconst list: Shape[] = [{ kind: 'circle', r: 1 }];\nfor (const v of list) {\n  if (isCircle(v)) console.log(v.r * 2);\n}\n";
const a = runTsc('predyes', { 'main.ts': withPred });
const b = runTsc('predno', { 'main.ts': plain });
console.log('errors with predicate', a.errors);
console.log('errors with boolean', b.errors);
console.log('message has predicate', b.out.includes('does not exist'));
clean(a.dir); clean(b.dir);
```

## ex_predicate.out

```
errors with predicate 0
errors with boolean 1
message has predicate true
```

## ex_readonly.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const base = "export {};\ntype Item = { name: string; qty: number };\n";
const a = runTsc('rofree', { 'main.ts': base + "const it: Item = { name: 'a', qty: 1 };\nit.qty = 2;\nconsole.log(it.qty);\n" });
const b = runTsc('rolock', { 'main.ts': base + "type Locked = { readonly name: string; readonly qty: number };\nconst it: Locked = { name: 'a', qty: 1 };\nit.qty = 2;\nconsole.log(it.qty);\n" });
console.log('errors without readonly', a.errors);
console.log('errors with readonly', b.errors);
console.log('message has readonly', b.out.includes('read-only'));
clean(a.dir); clean(b.dir);
```

## ex_readonly.out

```
errors without readonly 0
errors with readonly 1
message has readonly true
```

## ex_record.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const head = "export {};\ntype Mode = 'a' | 'b' | 'c';\n";
const a = runTsc('recmiss', { 'main.ts': head + "const m: Record<Mode, number> = { a: 1, b: 2 };\nconsole.log(m.a);\n" });
const b = runTsc('recfull', { 'main.ts': head + "const m: Record<Mode, number> = { a: 1, b: 2, c: 3 };\nconsole.log(m.a);\n" });
console.log('errors missing key', a.errors);
console.log('errors all keys', b.errors);
console.log('message has missing', a.out.includes('missing'));
clean(a.dir); clean(b.dir);
```

## ex_record.out

```
errors missing key 1
errors all keys 0
message has missing true
```

## ex_state.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const head = "export {};\ntype Ev = { t: 'load' } | { t: 'ok'; data: string } | { t: 'fail'; code: number };\ntype St = 'idle' | 'busy' | 'done' | 'error';\nfunction assertNever(x: never): never {\n  throw new Error('unhandled');\n}\nfunction next(s: St, e: Ev): St {\n  if (e.t === 'load') return 'busy';\n  if (e.t === 'ok') return 'done';\n";
const full = { 'main.ts': head + "  if (e.t === 'fail') return 'error';\n  return assertNever(e);\n}\nconsole.log(next('idle', { t: 'load' }));\n" };
const half = { 'main.ts': head + "  return assertNever(e);\n}\nconsole.log(next('idle', { t: 'load' }));\n" };
const a = runTsc('stfull', full);
const b = runTsc('sthalf', half);
console.log('errors all events', a.errors);
console.log('errors missing event', b.errors);
console.log('message has code', b.out.includes('never'));
clean(a.dir); clean(b.dir);
```

## ex_state.out

```
errors all events 0
errors missing event 1
message has code true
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
for e in ex_readonly ex_predicate ex_state ex_extend ex_record ex_parse; do
  node "$e.mjs" > "$e.out"
done
rm -rf exp-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
```

## sha256sums.txt

```
62e2d3ff65f86f4db2a34bc386a1918d79f0690a14da8a8b77151c2affce3cc5  ./ex_extend.mjs
0e5270bd6605c275bf5c7c28409e1823920d642056a89c46aa8f92d7e9a6732e  ./ex_extend.out
cd512c171776da56c46aea21f88bafcf1fab00a4781894044b6ac26f151a745d  ./ex_parse.mjs
06d4593743aaca40c5c0a3d3fc30be7e97109ef412bcd50452520ee013902a4a  ./ex_parse.out
80496d63354cc8e98d07244a330bd17f5b997a69b8504c6282b26897ef2bc02f  ./ex_predicate.mjs
79dc0d949ef4eed4258571ea85f647445e9c4193942af7d19d60d7dd410e77d9  ./ex_predicate.out
b3a60bf516d55abf047c806ed44d5b3009de72e15e4e3473ea1da92ec4f80769  ./ex_readonly.mjs
a6690a4ffdbb4f62181ff0bfb7718c926938997ad077c2b2a31a80596a18728b  ./ex_readonly.out
ac4f3b4144a50b9654521b25c5e24909eae4477c6cd76f94832193969e2aa1f7  ./ex_record.mjs
4def0a1165ce3a77cb1b2c65df03889ae0ece7d3debe7bbdb542aab182c3f3de  ./ex_record.out
8eaf4f3a998da3a180df8777f49b6bdebe1b4d01d8984632513785ea33360a8e  ./ex_state.mjs
b48940377efd24c0051a79d1bd98acc1006bbe8c89a025de901f46a90aeb8270  ./ex_state.out
ae4bbf13084b3cbea685d1605e5782f8d9d79582e3fff29300f2fe83972ac065  ./package-lock.json
6e05ea682feadf7785f075859a17cf9f595009f9e132caefbb3b0501e85e946f  ./package.json
85f4c751dee8bf04b1187cc593c9a1ee00ffbf2da2b5939c276582b9f8105b0c  ./regen.sh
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
