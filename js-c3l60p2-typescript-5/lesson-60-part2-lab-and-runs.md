# الدرس ٦٠ الجزء التاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء التاني من الدرس مع الناتج بتاعه زي ما طلع من التشغيل. الدرس من مخطط الكورس، صف الأربعة والستين: «TypeScript ٥: template literal types»، وهدفه «المتدرب يقيد القيم النصية بأنواع»، ومخرجه «مفاتيح API مقيدة».

كل الملفات اتشغّلت على نود نسخة v22.23.5 ومترجم تايب سكريبت نسخة 5.9.3، على لينكس معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المترجم بيتثبت من الشبكة مرة واحدة قبل التشغيل، ومجلد node_modules مش جزء من التسليم: سكربت regen.sh بيعمل التثبيت بنفسه لو المجلد مش موجود. كل سكربت من الستة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور الستة same متسجلة في runs.log. كل تجربة بتشتغل في مجلد مؤقت لوحدها بيتكتب من السكربت وبيتمسح بعده، والأصل ما بيتلمسش خالص.

أمر التحقق من البصمات من جوه مجلد final_runs:

```
cd final_runs && sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله من غير node_modules ومن غير نفسه: 17 سطر لـ17 ملف، ومنهم package-lock.json في السطر التلاتاشر.

عدد ملفات التشغيل: ست تجارب مسجلة (ex_split وex_nest وex_rec وex_loose وex_method وex_bound)، ولكل واحدة ملف مصدر وملف ناتج بنفس الاسم. أرشيف runs.zip بيلف كل ده جوه مجلد واحد اسمه final_runs، والملفات كلها تحت المسار ده. المجلد فيه 18 ملف، وملف البصمات فيه 17 سطر. أداة التشغيل المشتركة tools/tsrun.mjs مش تجربة لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأنه قايمته بتتقال في السطور اللي فوق.

## runs.log

```
regen 2026-12-06T15:30:17Z
node v22.23.5
typescript Version 5.9.3
platform Linux x86_64
tz Africa/Cairo
ex_split same
ex_nest same
ex_rec same
ex_loose same
ex_method same
ex_bound same
```

## tools/tsrun.mjs

```js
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

## ex_split

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const plain = `export {};
const raw = 'users/42';
const head: string = 'user';
console.log(head, raw);`;
const split = `export {};
type Head<S> = S extends \`\${infer H}/\${string}\` ? H : never;
const raw = 'users/42' as const;
const head: Head<typeof raw> = 'user';
console.log(head, raw);`;
const a = runTsc('splitplain', { 'main.ts': plain });
const b = runTsc('splitparts', { 'main.ts': split });
console.log('errors with a plain string', a.errors);
console.log('errors with the split parts', b.errors);
console.log('the wrong first part passed the plain one', a.errors === 0 && b.errors === 1);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors with a plain string 0
errors with the split parts 1
the wrong first part passed the plain one true
```

## ex_nest

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const plain = `export {};
type Tagged<T> = { [K in keyof T]: T[K] };
type User = { name: string };
const t: Tagged<User> = { name: 'x' };
console.log(t['tag:name']);`;
const nested = `export {};
type Tagged<T> = { [K in keyof T as \`tag:\${string & K}\`]: T[K] };
type User = { name: string };
const t: Tagged<User> = { 'tag:name': 'x' };
console.log(t['tag:name']);`;
const a = runTsc('nestplain', { 'main.ts': plain });
const b = runTsc('nesttag', { 'main.ts': nested });
console.log('errors with plain keys', a.errors);
console.log('errors with tagged keys', b.errors);
console.log('the tagged name exists only in the second', a.errors === 1 && b.errors === 0);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors with plain keys 1
errors with tagged keys 0
the tagged name exists only in the second true
```

## ex_rec

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const plain = `export {};
const seg: string = 'comments';
console.log(seg);`;
const union = `export {};
type Segments<S> = S extends \`\${infer H}/\${infer R}\` ? H | Segments<R> : S;
const seg: Segments<'users/42/posts'> = 'comments';
console.log(seg);`;
const a = runTsc('recplain', { 'main.ts': plain });
const b = runTsc('recunion', { 'main.ts': union });
console.log('errors with a plain string', a.errors);
console.log('errors with the segment union', b.errors);
console.log('the missing segment passed the plain one', a.errors === 0 && b.errors === 1);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors with a plain string 0
errors with the segment union 1
the missing segment passed the plain one true
```

## ex_loose

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const plain = `export {};
const k: string = 'API/users';
console.log(k);`;
const tight = `export {};
type Route = \`api/\${string}\`;
const k: Route = 'API/users';
console.log(k);`;
const a = runTsc('looseplein', { 'main.ts': plain });
const b = runTsc('loosetight', { 'main.ts': tight });
console.log('errors with a plain string', a.errors);
console.log('errors with the tight prefix', b.errors);
console.log('the upper case key passed the plain one', a.errors === 0 && b.errors === 1);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors with a plain string 0
errors with the tight prefix 1
the upper case key passed the plain one true
```

## ex_method

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const plain = `export {};
const key: string = 'PUT /users';
console.log(key);`;
const composed = `export {};
type Method = 'GET' | 'POST';
type Key = \`\${Method} /users\`;
const key: Key = 'PUT /users';
console.log(key);`;
const a = runTsc('methodplain', { 'main.ts': plain });
const b = runTsc('methodkey', { 'main.ts': composed });
console.log('errors with a plain string key', a.errors);
console.log('errors with the composed key', b.errors);
console.log('the wrong method passed the plain one', a.errors === 0 && b.errors === 1);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors with a plain string key 0
errors with the composed key 1
the wrong method passed the plain one true
```

## ex_bound

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const without = `export {};
type Route = \`/users/\${string}\`;
const raw: string = '/user/42';
const r: Route = raw;
console.log(r);`;
const after = `export {};
type Route = \`/users/\${string}\`;
function isRoute(x: string): x is Route { return x.startsWith('/users/'); }
const raw: string = '/user/42';
if (!isRoute(raw)) { throw new Error('bad route'); }
const r: Route = raw;
console.log(r);`;
const a = runTsc('boundnone', { 'main.ts': without });
const b = runTsc('boundcheck', { 'main.ts': after });
console.log('errors without a check', a.errors);
console.log('errors after the check', b.errors);
console.log('the check narrowed the value', a.errors === 1 && b.errors === 0);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors without a check 1
errors after the check 0
the check narrowed the value true
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد النواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node على المسار، وبيعمل تثبيت المترجم مرة واحدة لو node_modules مش موجود. منشور للشفافية وعشان تعيد التجربة بنفسك.

```sh
#!/bin/sh
set -e
export TZ=Africa/Cairo
if [ ! -d node_modules ]; then npm install; fi
: > runs.log
echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> runs.log
echo "node $(node -v)" >> runs.log
echo "typescript $(node node_modules/typescript/bin/tsc -v)" >> runs.log
echo "platform $(uname -s) $(uname -m)" >> runs.log
echo "tz $TZ" >> runs.log
for e in ex_split ex_nest ex_rec ex_loose ex_method ex_bound; do
  node "$e.mjs" > "$e.out"
  node "$e.mjs" > /tmp/rerun60b.txt
  if cmp -s "$e.out" /tmp/rerun60b.txt; then echo "$e same" >> runs.log; else echo "$e DIFF" >> runs.log; fi
done
rm -rf exp-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
```

## ملفات المشروع

### package.json

```json
{"name":"ts-demo","private":true,"type":"module","version":"1.0.0","scripts":{"build":"tsc"},"devDependencies":{"typescript":"^5.6.0"}}
```

### package-lock.json

ملف القفل اللي بيحدد نسخة المترجم بالظبط. متولد آليًا من التثبيت الأول، ومنسوخ هنا بالكامل، وبصمته في sha256sums.txt زي كل ملف.

```json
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
