# الدرس ٥٨ الجزء التاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في المشروع مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء التاني متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب وست ملفات ناتج: تجربة للنوع الافتراضي، وتجربة للنوعين، وتجربة للواجهة العامة، وتجربة للصنف العام، وتجربة للقيد المركب، وتجربة للدالة غير المتزامنة. ومعاهم ملف الحزم وسكريبت توليد وأداة التشغيل وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من المجلد قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه ستاشر سطر، والمجلد كله فيه سبعتاشر مدخل، والناقص في القايمة ملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة مع ملف الحزم وسكريبت التوليد وأداة التشغيل وملف البصمات، وخد نسخة قبل أي تشغيل.

2. شغل سكريبت التوليد، وسجل سطر النجاح، وقارن البصمات بالنسخة الأصلية.

3. سجل من تجربة النوع الافتراضي العدد من غير الافتراضي والعدد معه، وهل الرسالة ذكرت إن النوع محتاج باراميتر.

4. سجل من تجربة النوعين العدد في النسخة الواسعة والعدد في النسخة العامة، وهل الرسالة حددت النوع المتوقع.

5. سجل من تجربة الواجهة العدد في الواجهة العامة والعدد في الواجهة الواسعة.

6. سجل من تجربة الصنف العدد في الصنف العام والعدد في الصنف الواسع، وهل الرسالة ذكرت القيمة الفاضية.

7. سجل من تجربة القيد المركب العدد بقيد رقمي والعدد من غير قيد.

8. سجل من تجربة الدالة غير المتزامنة العدد في النسخة العامة والعدد في النسخة الواسعة، وهل الرسالة ذكرت اسم الدالة الغلط.

9. اكتب في ملف التسليم جدول فيه كل تجربة، والسؤال اللي بتجاوب عليه، والسطر اللي بيثبت الحكم.

10. أضف دالة جديدة للمكتبة الصغيرة في ملف تجربة النوعين، وسجل العدد، وبعدها رجع الملف زي ما كان.

11. أعد التوليد مرة تانية، وقارن البصمات بالنسخة الأصلية، وسجل هل كل الملفات رجعت زي ما كانت.

12. راجع الجدول على الدرس، واللي مش مقاس سجله على إنه مش مقاس.

## ex_async.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const gen = "export {};\nasync function load<T>(url: string, parse: (s: string) => T): Promise<T> { const r = await fetch(url); return parse(await r.text()); }\nload('u', (s) => Number(s)).then((v) => v.toUpperCase());\n";
const loose = "export {};\nasync function load(url: string, parse: any): Promise<any> { const r = await fetch(url); return parse(await r.text()); }\nload('u', (s: any) => Number(s)).then((v: any) => v.toUpperCase());\n";
const a = runTsc('asgen', { 'main.ts': gen });
const b = runTsc('asloose', { 'main.ts': loose });
console.log('errors generic async', a.errors);
console.log('errors loose async', b.errors);
console.log('message has toUpperCase', a.out.includes('toUpperCase'));
clean(a.dir); clean(b.dir);
```

## ex_async.out

```
errors generic async 1
errors loose async 0
message has toUpperCase true
```

## ex_bound.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const narrow = "export {};\nfunction sum<T extends number>(xs: T[]): number { return xs.reduce((a, b) => a + b, 0); }\nconsole.log(sum(['a', 'b']));\n";
const wide = "export {};\nfunction sum<T>(xs: T[]): number { return xs.reduce((a: any, b: any) => a + b, 0); }\nconsole.log(sum(['a', 'b']));\n";
const a = runTsc('bnarrow', { 'main.ts': narrow });
const b = runTsc('bwide', { 'main.ts': wide });
console.log('errors bounded', a.errors);
console.log('errors unbounded', b.errors);
console.log('message has number', a.out.includes('number'));
clean(a.dir); clean(b.dir);
```

## ex_bound.out

```
errors bounded 2
errors unbounded 0
message has number true
```

## ex_clsm.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const gen = "export {};\nclass Stack<T> { items: T[] = []; push(v: T) { this.items.push(v); } pop(): T | undefined { return this.items.pop(); } }\nconst s = new Stack<number>();\ns.push(1);\nconst t: string = s.pop();\nconsole.log(t);\n";
const anyv = "export {};\nclass Stack { items: any[] = []; push(v: any) { this.items.push(v); } pop(): any { return this.items.pop(); } }\nconst s = new Stack();\ns.push(1);\nconst t: string = s.pop();\nconsole.log(t);\n";
const a = runTsc('clgen', { 'main.ts': gen });
const b = runTsc('clany', { 'main.ts': anyv });
console.log('errors generic class', a.errors);
console.log('errors any class', b.errors);
console.log('message has undefined', a.out.includes('undefined'));
clean(a.dir); clean(b.dir);
```

## ex_clsm.out

```
errors generic class 1
errors any class 0
message has undefined true
```

## ex_default.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const nodef = "export {};\ntype Box<T> = { value: T };\nconst b: Box = { value: 1 };\nconsole.log(b.value);\n";
const def = "export {};\ntype Box<T = string> = { value: T };\nconst b: Box = { value: 'a' };\nconsole.log(b.value);\n";
const a = runTsc('defnone', { 'main.ts': nodef });
const b = runTsc('defyes', { 'main.ts': def });
console.log('errors without default', a.errors);
console.log('errors with default', b.errors);
console.log('message has generic', a.out.includes('type argument'));
clean(a.dir); clean(b.dir);
```

## ex_default.out

```
errors without default 1
errors with default 0
message has generic true
```

## ex_iface.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const gen = "export {};\ninterface Store<T> { get(k: string): T; put(k: string, v: T): void }\nconst s: Store<number> = { get: () => 1, put: (k, v) => {} };\nconst t: string = s.get('a');\nconsole.log(t);\n";
const anyv = "export {};\ninterface Store { get(k: string): any; put(k: string, v: any): void }\nconst s: Store = { get: () => 1, put: (k, v) => {} };\nconst t: string = s.get('a');\nconsole.log(t);\n";
const a = runTsc('ifgen', { 'main.ts': gen });
const b = runTsc('ifany', { 'main.ts': anyv });
console.log('errors generic interface', a.errors);
console.log('errors any interface', b.errors);
console.log('message has number', a.out.includes('number'));
clean(a.dir); clean(b.dir);
```

## ex_iface.out

```
errors generic interface 1
errors any interface 0
message has number true
```

## ex_pair.mjs

```
import { runTsc, clean } from './tools/tsrun.mjs';
const loose = "export {};\nfunction pair(a: any, b: any): any[] { return [a, b]; }\nconst p = pair('x', 2);\nconst n: number = p[0];\nconsole.log(n);\n";
const gen = "export {};\nfunction pair<A, B>(a: A, b: B): [A, B] { return [a, b]; }\nconst p = pair('x', 2);\nconst n: number = p[0];\nconsole.log(n);\n";
const a = runTsc('pairloose', { 'main.ts': loose });
const b = runTsc('pairgen', { 'main.ts': gen });
console.log('errors loose pair', a.errors);
console.log('errors generic pair', b.errors);
console.log('message has string', b.out.includes('string'));
clean(a.dir); clean(b.dir);
```

## ex_pair.out

```
errors loose pair 0
errors generic pair 1
message has string true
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
for e in ex_default ex_pair ex_iface ex_clsm ex_async ex_bound; do
  node "$e.mjs" > "$e.out"
done
rm -rf exp-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
```

## sha256sums.txt

```
cbad6e4609b0b006ad0a9a2ba5f27ae5172f76f703ef182bda4e779abc9e69d4  ./ex_async.mjs
cd0f5b43c897c7bea6774312f0a682f519075a24fe25cbac8208cd6824827f6c  ./ex_async.out
a340a70c2d9445a3dbaab09e915a7d283d6e5838f30233addbaae01c9c08caab  ./ex_bound.mjs
52e122a5c5ae51460e5ca0bbf50527e6b58736ebf95c311f43a436ba46b60d2a  ./ex_bound.out
f89f46b53ea117bc704f59a7fb7255a5cf2f44ff31a66f401d5e17e411737c15  ./ex_clsm.mjs
d63368bd956466e6bc7c3fa44776ee669268123ae84d0e20bb945e3c3f226ef0  ./ex_clsm.out
d8ff9220cdaf7bc804e1274331af2a0194a9924b95d3084e133a352252b0a4e2  ./ex_default.mjs
0aacbf582f26cd544c0ca5738d68c5dfb97ab2226096a814af60a1a1e12bdbcf  ./ex_default.out
49a6906afa9eb640ea317657413fd47d69b4bd1209cb79ec77f125e411f7de11  ./ex_iface.mjs
951329a7a6de3531b506d2c6bc2441ed38274e9f59724b487c690a1491ff03bb  ./ex_iface.out
3176a73dd38dd7705421805f8864895256692346285a3f2bc273eff80bc20f7b  ./ex_pair.mjs
81e886242affd3dcbbc2a0866038a2e716f1d78786cad069569f43b7924134e8  ./ex_pair.out
ae4bbf13084b3cbea685d1605e5782f8d9d79582e3fff29300f2fe83972ac065  ./package-lock.json
6e05ea682feadf7785f075859a17cf9f595009f9e132caefbb3b0501e85e946f  ./package.json
1873e8c9e4a325b1f5c2f147465abfb5821f2a50ca80c3d68c27280ce26e0864  ./regen.sh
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
