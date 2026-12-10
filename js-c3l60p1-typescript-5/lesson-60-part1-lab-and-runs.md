# الدرس ٦٠ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الأول من الدرس مع الناتج بتاعه زي ما طلع من التشغيل. الدرس من مخطط الكورس، صف الأربعة والستين: «TypeScript ٥: template literal types»، وهدفه «المتدرب يقيد القيم النصية بأنواع»، ومخرجه «مفاتيح API مقيدة».

كل الملفات اتشغّلت على نود نسخة v22.23.5 ومترجم تايب سكريبت نسخة 5.9.3، على لينكس معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المترجم بيتثبت من الشبكة مرة واحدة قبل التشغيل، ومجلد node_modules مش جزء من التسليم: سكربت regen.sh بيعمل التثبيت بنفسه لو المجلد مش موجود. كل سكربت من الستة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور الستة same متسجلة في runs.log. كل تجربة بتشتغل في مجلد مؤقت لوحدها بيتكتب من السكربت وبيتمسح بعده، والأصل ما بيتلمسش خالص.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله من غير node_modules ومن غير نفسه: 17 سطر لـ17 ملف، ومنهم package-lock.json في السطر التلاتاشر.

عدد ملفات التشغيل: ست تجارب مسجلة (ex_route وex_case وex_evt وex_ver وex_uni وex_key)، ولكل واحدة ملف مصدر وملف ناتج بنفس الاسم. المجلد كله فيه 18 ملف، وملف البصمات فيه 17 سطر. أداة التشغيل المشتركة tools/tsrun.mjs مش تجربة لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأنه قايمته بتتقال في السطور اللي فوق.

## runs.log

```
regen 2026-12-06T15:21:39Z
node v22.23.5
typescript Version 5.9.3
platform Linux x86_64
tz Africa/Cairo
ex_route same
ex_case same
ex_evt same
ex_ver same
ex_uni same
ex_key same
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

## ex_route

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const plain = `export {};
type Handler = () => string;
const routes: Record<string, Handler> = {};
routes['/users/42'] = () => 'ok';
routes['/user/42'] = () => 'ok';
console.log(Object.keys(routes).length);`;
const tpl = `export {};
type Handler = () => string;
type UserRoute = \`/users/\${string}\`;
const routes: Record<UserRoute, Handler> = {};
routes['/users/42'] = () => 'ok';
routes['/user/42'] = () => 'ok';
console.log(Object.keys(routes).length);`;
const a = runTsc('routeplain', { 'main.ts': plain });
const b = runTsc('routetpl', { 'main.ts': tpl });
console.log('errors with plain string keys', a.errors);
console.log('errors with template keys', b.errors);
console.log('the short path passed the plain one', a.errors === 0 && b.errors === 1);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors with plain string keys 0
errors with template keys 1
the short path passed the plain one true
```

## ex_case

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const plain = `export {};
type Action = string;
const a: Action = 'save';
console.log(a);`;
const upper = `export {};
type Action = Uppercase<'save' | 'delete'>;
const a: Action = 'save';
console.log(a);`;
const a = runTsc('caseplain', { 'main.ts': plain });
const b = runTsc('caseupper', { 'main.ts': upper });
console.log('errors with plain string', a.errors);
console.log('errors with uppercase keys', b.errors);
console.log('the lowercase value passed the plain one', a.errors === 0 && b.errors === 1);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors with plain string 0
errors with uppercase keys 1
the lowercase value passed the plain one true
```

## ex_evt

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const plain = `export {};
type Event = 'click' | 'focus';
type Handlers = { [K in Event]: () => void };
const h: Handlers = { click: () => {}, focus: () => {} };
h.onClick();`;
const tpl = `export {};
type Event = 'click' | 'focus';
type Handlers = { [K in Event as \`on\${Capitalize<K>}\`]: () => void };
const h: Handlers = { onClick: () => {}, onFocus: () => {} };
h.onClick();`;
const a = runTsc('evtplain', { 'main.ts': plain });
const b = runTsc('evttpl', { 'main.ts': tpl });
console.log('errors with plain keys', a.errors);
console.log('errors with on prefix keys', b.errors);
console.log('the handler name exists only in the second', a.errors === 1 && b.errors === 0);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors with plain keys 1
errors with on prefix keys 0
the handler name exists only in the second true
```

## ex_ver

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const manual = `export {};
const raw = 'v13';
const major: number = 12;
console.log(major, raw);`;
const extracted = `export {};
type Major<S extends string> = S extends \`v\${infer N extends number}\` ? N : never;
const raw = 'v13' as const;
const major: Major<typeof raw> = 12;
console.log(major, raw);`;
const a = runTsc('vermanual', { 'main.ts': manual });
const b = runTsc('verinfer', { 'main.ts': extracted });
console.log('errors with a typed number', a.errors);
console.log('errors with the number read from the string', b.errors);
console.log('the two numbers disagree and only the second sees it', a.errors === 0 && b.errors === 1);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors with a typed number 0
errors with the number read from the string 1
the two numbers disagree and only the second sees it true
```

## ex_uni

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const plain = `export {};
type EventName = string;
const e: EventName = 'click-tablet';
console.log(e);`;
const cross = `export {};
type Action = 'click' | 'focus';
type Device = 'desktop' | 'mobile';
type EventName = \`\${Action}-\${Device}\`;
const e: EventName = 'click-tablet';
console.log(e);`;
const a = runTsc('uniplain', { 'main.ts': plain });
const b = runTsc('unicross', { 'main.ts': cross });
console.log('errors with a plain string', a.errors);
console.log('errors with the combined keys', b.errors);
console.log('the missing device passed the plain one', a.errors === 0 && b.errors === 1);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors with a plain string 0
errors with the combined keys 1
the missing device passed the plain one true
```

## ex_key

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const hand = `export {};
const endpoints = { list: '/items', create: '/items', status: '/health' };
type Key = 'list' | 'create';
const api: Record<Key, string> = { list: endpoints.list, create: endpoints.create };
const s = api.status;
console.log(s);`;
const derived = `export {};
const endpoints = { list: '/items', create: '/items', status: '/health' };
type Key = keyof typeof endpoints;
const api: Record<Key, string> = { list: endpoints.list, create: endpoints.create, status: endpoints.status };
const s = api.status;
console.log(s);`;
const a = runTsc('keyhand', { 'main.ts': hand });
const b = runTsc('keyderived', { 'main.ts': derived });
console.log('errors with the hand written keys', a.errors);
console.log('errors with the keys taken from the object', b.errors);
console.log('the new key is missing from the hand written list', a.errors === 1 && b.errors === 0);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors with the hand written keys 1
errors with the keys taken from the object 0
the new key is missing from the hand written list true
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
for e in ex_route ex_case ex_evt ex_ver ex_uni ex_key; do
  node "$e.mjs" > "$e.out"
  node "$e.mjs" > /tmp/rerun60a.txt
  if cmp -s "$e.out" /tmp/rerun60a.txt; then echo "$e same" >> runs.log; else echo "$e DIFF" >> runs.log; fi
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
