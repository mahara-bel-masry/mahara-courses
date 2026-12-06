# الدرس ٥٨ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في المشروع مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء الأول متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب وست ملفات ناتج: تجربة للدالة اللي بتاخد أي نوع، وتجربة للقيد، وتجربة للمفاتيح، وتجربة لإعادة الاستخدام، وتجربة للحاوية، وتجربة للتحويل. ومعاهم ملف الحزم وسكريبت توليد وأداة التشغيل وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من المجلد قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه ستاشر سطر، والمجلد كله فيه سبعتاشر مدخل، والناقص في القايمة ملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة مع ملف الحزم وسكريبت التوليد وأداة التشغيل وملف البصمات، وخد نسخة قبل أي تشغيل.

2. شغل سكريبت التوليد، وسجل سطر النجاح، وقارن البصمات بالنسخة الأصلية.

3. سجل من تجربة الدالة اللي بتاخد أي نوع العدد في حالة النوع الواسع والعدد في حالة النوع العام، وهل الرسالة ذكرت اسم الخاصية الغلط.

4. سجل من تجربة القيد العدد من غير القيد والعدد معه، وهل الرسالة بينت الخاصية المفقودة.

5. سجل من تجربة المفاتيح العدد مع المفتاح الحر والعدد مع المفتاح المقيد، وهل الرسالة عرضت الاسم الغلط.

6. سجل من تجربة إعادة الاستخدام العدد في النسخة المكتوبة لنوع واحد والعدد في النسخة العامة.

7. سجل من تجربة الحاوية العدد في الحاوية العامة والعدد في الحاوية الواسعة، وهل الرسالة ذكرت الدالة النصية.

8. سجل من تجربة التحويل العدد في النسخة الواسعة والعدد في النسخة العامة.

9. اكتب في ملف التسليم جدول فيه كل تجربة، والسؤال اللي بتجاوب عليه، والسطر اللي بيثبت الحكم.

10. أضف دالة جديدة للمكتبة الصغيرة في ملف تجربة التحويل، وسجل العدد، وبعدها رجع الملف زي ما كان.

11. أعد التوليد مرة تانية، وقارن البصمات بالنسخة الأصلية، وسجل هل كل الملفات رجعت زي ما كانت.

12. راجع الجدول على الدرس، واللي مش مقاس سجله على إنه مش مقاس.

## ex_any.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const anyv = "export {};\nfunction pick(x: any) { return x; }\nconst v = pick({ name: 'a' });\nconsole.log(v.nmae);\n";
const gen = "export {};\nfunction pick<T>(x: T): T { return x; }\nconst v = pick({ name: 'a' });\nconsole.log(v.nmae);\n";
const a = runTsc('anyv', { 'main.ts': anyv });
const b = runTsc('genv', { 'main.ts': gen });
console.log('errors with any', a.errors);
console.log('errors with generic', b.errors);
console.log('message has nmae', b.out.includes('nmae'));
clean(a.dir); clean(b.dir);
```

## ex_any.out

```
errors with any 0
errors with generic 1
message has nmae true
```

## ex_box.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const gen = "export {};\nclass Box<T> { constructor(public value: T) {} }\nconst b = new Box(1);\nconsole.log(b.value.toUpperCase());\n";
const anyb = "export {};\nclass Box { constructor(public value: any) {} }\nconst b = new Box(1);\nconsole.log(b.value.toUpperCase());\n";
const a = runTsc('boxgen', { 'main.ts': gen });
const b = runTsc('boxany', { 'main.ts': anyb });
console.log('errors generic box', a.errors);
console.log('errors any box', b.errors);
console.log('message has toUpperCase', a.out.includes('toUpperCase'));
clean(a.dir); clean(b.dir);
```

## ex_box.out

```
errors generic box 1
errors any box 0
message has toUpperCase true
```

## ex_constraint.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const loose = "export {};\nfunction idOf<T>(x: T) { return x.id; }\nconsole.log(idOf({ id: '1' }));\n";
const bound = "export {};\nfunction idOf<T extends { id: string }>(x: T): string { return x.id; }\nconsole.log(idOf({ id: '1' }));\n";
const a = runTsc('cloose', { 'main.ts': loose });
const b = runTsc('cbound', { 'main.ts': bound });
console.log('errors without constraint', a.errors);
console.log('errors with constraint', b.errors);
console.log('message has id', a.out.includes("'id'"));
clean(a.dir); clean(b.dir);
```

## ex_constraint.out

```
errors without constraint 1
errors with constraint 0
message has id true
```

## ex_keyof.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const loose = "export {};\nfunction get(o: any, k: string): any { return o[k]; }\nconst row = { title: 'a', size: 2 };\nconsole.log(get(row, 'titel'));\n";
const keyed = "export {};\nfunction get<T, K extends keyof T>(o: T, k: K): T[K] { return o[k]; }\nconst row = { title: 'a', size: 2 };\nconsole.log(get(row, 'titel'));\n";
const a = runTsc('kloose', { 'main.ts': loose });
const b = runTsc('kkeyed', { 'main.ts': keyed });
console.log('errors with any key', a.errors);
console.log('errors with keyof', b.errors);
console.log('message has titel', b.out.includes('titel'));
clean(a.dir); clean(b.dir);
```

## ex_keyof.out

```
errors with any key 0
errors with keyof 1
message has titel true
```

## ex_map.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const loose = "export {};\nfunction mapAll(items: any[], f: any): any[] { return items.map(f); }\nconst out: string[] = mapAll([1, 2], (n: number) => n * 2);\nconsole.log(out.join(','));\n";
const gen = "export {};\nfunction mapAll<T, R>(items: T[], f: (x: T) => R): R[] { return items.map(f); }\nconst out: string[] = mapAll([1, 2], (n: number) => n * 2);\nconsole.log(out.join(','));\n";
const a = runTsc('mloose', { 'main.ts': loose });
const b = runTsc('mgen', { 'main.ts': gen });
console.log('errors loose map', a.errors);
console.log('errors generic map', b.errors);
console.log('message has number', b.out.includes('number'));
clean(a.dir); clean(b.dir);
```

## ex_map.out

```
errors loose map 0
errors generic map 1
message has number true
```

## ex_reuse.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const dup = "export {};\nfunction firstText(items: string[]): string { return items[0]; }\nconsole.log(firstText([1, 2]));\n";
const gen = "export {};\nfunction first<T>(items: T[]): T { return items[0]; }\nconsole.log(first([1, 2]));\n";
const a = runTsc('rdup', { 'main.ts': dup });
const b = runTsc('rgen', { 'main.ts': gen });
console.log('errors fixed type', a.errors);
console.log('errors generic', b.errors);
console.log('message has number', a.out.includes('number'));
clean(a.dir); clean(b.dir);
```

## ex_reuse.out

```
errors fixed type 2
errors generic 0
message has number true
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
for e in ex_any ex_constraint ex_keyof ex_reuse ex_box ex_map; do
  node "$e.mjs" > "$e.out"
done
rm -rf exp-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
```

## sha256sums.txt

```
196e7f0e100b4dbc80d3b79b19f9df669c26edc9c4fd7c7057235d50cb8a4a9c  ./ex_any.mjs
06c5e46abd8d24e6291a216e075e17dc1900071ab0ee64b2686c5064ac7d1eed  ./ex_any.out
42f0b721a62ab09b6d91e32b5942a2742cc66c39ed8675f836db8093c746293d  ./ex_box.mjs
7933dd11569635d27ee57117594de64d04d066a2fc707237982501989d9b2ad7  ./ex_box.out
a84521712eba20f787b127434fe86e0d31b02a9aae062d1e4396f7548062c17b  ./ex_constraint.mjs
af6f5871be8c8eca06bba5b159f88a22f7be01274589f806695fd9a091a43122  ./ex_constraint.out
5a466617bb84cf908105449c86d62315a1c74fee59c4fa4b9de0fbef87ec68ff  ./ex_keyof.mjs
6cad38dc91ce7e9475b51ddda34299cb69a7be70b656aca380568f2dc9872a18  ./ex_keyof.out
0ae71689eabd61391ba8c93d962245f569b7451eb33d98fe35636836fbf4bb92  ./ex_map.mjs
a5c3bd930e8925e57e46e9c8a6279d7ce3d54c0e55a54bdb9a5daa9dbf2f8f66  ./ex_map.out
c9b360ffa59a377108113fa751fcff9084d83726b9a6f339f2f1496648f816c1  ./ex_reuse.mjs
e404e191a34ada644630faa34913b83c6acb041943ee118825da0c24e8a17660  ./ex_reuse.out
ae4bbf13084b3cbea685d1605e5782f8d9d79582e3fff29300f2fe83972ac065  ./package-lock.json
6e05ea682feadf7785f075859a17cf9f595009f9e132caefbb3b0501e85e946f  ./package.json
bc586a3a17d12bc11e1431d6008df847a6427710a83dd46eb79dabadfc7ed21d  ./regen.sh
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
