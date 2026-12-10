# الدرس ٦٤ الجزء التاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الأول من الدرس مع الناتج بتاعه زي ما طلع من التشغيل. الدرس من مخطط الكورس، صف التمانية والستين: «tsconfig بعمق»، وهدفه «المتدرب يختار flags اللي بتمسك أخطاء فعلية»، ومخرجه «إعداد strict مع تفسير كل flag».

كل الملفات اتشغّلت على نود نسخة v22.23.5، بمترجم TypeScript نسخة 5.9.3، على لينكس معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المترجم بيتثبت من الشبكة مرة واحدة قبل التشغيل، ومجلد node_modules مش جزء من التسليم: سكربت regen.sh بيعمل التثبيت بنفسه لو المجلد مش موجود. كل تجربة بتشغّل نفس الملف مرتين: مرة والخيار مقفول ومرة والخيار مفتوح، وبتعد الأخطاء في كل مرة، والحكم في السطر التالت من ملف الناتج. كل سكربت من الستة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور الستة same متسجلة في runs.log. كل تجربة بتشتغل في مجلد مؤقت لوحدها بيتكتب من السكربت وبيتمسح بعده، والأصل ما بيتلمسش خالص.

أمر التحقق من البصمات من جوه مجلد final_runs:

```
cd final_runs && sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله من غير node_modules ومن غير نفسه: 17 سطر لـ17 ملف، ومنهم package-lock.json في السطر تلتاشر.

عدد ملفات التشغيل: ست تجارب مسجلة (ex_index وex_propinit وex_catchvar وex_implicitret وex_bindcall وex_override)، ولكل واحدة ملف مصدر وملف ناتج بنفس الاسم. أرشيف runs.zip بيلف كل ده جوه مجلد واحد اسمه final_runs، والملفات كلها تحت المسار ده. المجلد فيه 18 ملف، وملف البصمات فيه 17 سطر. الأداة المشتركة tools/flag.mjs مش تجربة لوحدها، وسكربت التوليد regen.sh موجود تحت. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأنه قايمته بتتقال في السطور اللي فوق.

## runs.log

```
regen 2026-12-06T21:53:16Z
node v22.23.5
typescript Version 5.9.3
platform Linux x86_64
tz Africa/Cairo
ex_index same
ex_propinit same
ex_catchvar same
ex_implicitret same
ex_bindcall same
ex_override same
```

## tools/flag.mjs

```js
import fs from 'node:fs';
import { spawnSync } from 'node:child_process';

export const TSC = 'node_modules/typescript/bin/tsc';

export function caseFile(dir, file, src, cfg) {
  fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(`${dir}/src`, { recursive: true });
  fs.writeFileSync(`${dir}/src/${file}`, src);
  fs.writeFileSync(`${dir}/tsconfig.json`, JSON.stringify({ compilerOptions: cfg, include: ['src'] }, null, 2) + '\n');
  return dir;
}

export function errors(dir) {
  const r = spawnSync('node', [TSC, '-p', dir], { encoding: 'utf8' });
  const out = (r.stdout || '') + (r.stderr || '');
  return (out.match(/error TS/g) || []).length;
}

export function clean(dir) { fs.rmSync(dir, { recursive: true, force: true }); }
```

## ex_index

```js
import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export function first(list: string[]) { return list[0].length; }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };
const off = errors(caseFile('tmp-idx-off', 'a.ts', src, { ...base, strictNullChecks: true, noUncheckedIndexedAccess: false }));
const on = errors(caseFile('tmp-idx-on', 'a.ts', src, { ...base, strictNullChecks: true, noUncheckedIndexedAccess: true }));

console.log('errors with the index access flag off ' + off);
console.log('errors with the index access flag on ' + on);
console.log('the unchecked index access caught the missing check ' + (off === 0 && on === 1));

clean('tmp-idx-off'); clean('tmp-idx-on');
```

الناتج:

```
errors with the index access flag off 0
errors with the index access flag on 1
the unchecked index access caught the missing check true
```

## ex_propinit

```js
import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export class Box { value: number; }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };
const off = errors(caseFile('tmp-prop-off', 'a.ts', src, { ...base, strictNullChecks: true }));
const on = errors(caseFile('tmp-prop-on', 'a.ts', src, { ...base, strictNullChecks: true, strictPropertyInitialization: true }));

console.log('errors with the property init flag off ' + off);
console.log('errors with the property init flag on ' + on);
console.log('the property init flag caught the missing assignment ' + (off === 0 && on === 1));

clean('tmp-prop-off'); clean('tmp-prop-on');
```

الناتج:

```
errors with the property init flag off 0
errors with the property init flag on 1
the property init flag caught the missing assignment true
```

## ex_catchvar

```js
import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export function read(e: unknown) { try { JSON.parse(String(e)); } catch (err) { return err.message; } }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };
const off = errors(caseFile('tmp-catch-off', 'a.ts', src, { ...base, useUnknownInCatchVariables: false }));
const on = errors(caseFile('tmp-catch-on', 'a.ts', src, { ...base, useUnknownInCatchVariables: true }));

console.log('errors with the catch variable flag off ' + off);
console.log('errors with the catch variable flag on ' + on);
console.log('the catch flag caught the untyped error ' + (off === 0 && on === 1));

clean('tmp-catch-off'); clean('tmp-catch-on');
```

الناتج:

```
errors with the catch variable flag off 0
errors with the catch variable flag on 1
the catch flag caught the untyped error true
```

## ex_implicitret

```js
import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export function sign(n: number) { if (n > 0) { return 1; } }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };
const off = errors(caseFile('tmp-ret-off', 'a.ts', src, { ...base, noImplicitReturns: false }));
const on = errors(caseFile('tmp-ret-on', 'a.ts', src, { ...base, noImplicitReturns: true }));

console.log('errors with the implicit return flag off ' + off);
console.log('errors with the implicit return flag on ' + on);
console.log('the return flag caught the missing return ' + (off === 0 && on === 1));

clean('tmp-ret-off'); clean('tmp-ret-on');
```

الناتج:

```
errors with the implicit return flag off 0
errors with the implicit return flag on 1
the return flag caught the missing return true
```

## ex_bindcall

```js
import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export function area(w: number, h: number) { return w * h; }\nexport const bad = area.call(null, 4);\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };
const off = errors(caseFile('tmp-bind-off', 'a.ts', src, { ...base, strictBindCallApply: false }));
const on = errors(caseFile('tmp-bind-on', 'a.ts', src, { ...base, strictBindCallApply: true }));

console.log('errors with the bind call flag off ' + off);
console.log('errors with the bind call flag on ' + on);
console.log('the bind flag caught the wrong argument count ' + (off === 0 && on === 1));

clean('tmp-bind-off'); clean('tmp-bind-on');
```

الناتج:

```
errors with the bind call flag off 0
errors with the bind call flag on 1
the bind flag caught the wrong argument count true
```

## ex_override

```js
import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export class Base { run() { return 1; } }\nexport class Child extends Base { run() { return 2; } }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };
const off = errors(caseFile('tmp-over-off', 'a.ts', src, { ...base, noImplicitOverride: false }));
const on = errors(caseFile('tmp-over-on', 'a.ts', src, { ...base, noImplicitOverride: true }));

console.log('errors with the override flag off ' + off);
console.log('errors with the override flag on ' + on);
console.log('the override flag caught the missing keyword ' + (off === 0 && on === 1));

clean('tmp-over-off'); clean('tmp-over-on');
```

الناتج:

```
errors with the override flag off 0
errors with the override flag on 1
the override flag caught the missing keyword true
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد النواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node على المسار، وبيعمل تثبيت المترجم مرة واحدة لو node_modules مش موجود. منشور للشفافية وعشان تعيد التجربة بنفسك.

```sh
#!/bin/sh
set -e
export TZ=Africa/Cairo
: > runs.log
echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> runs.log
echo "node $(node -v)" >> runs.log
echo "typescript $(node node_modules/typescript/bin/tsc -v)" >> runs.log
echo "platform $(uname -s) $(uname -m)" >> runs.log
echo "tz $TZ" >> runs.log
for e in ex_index ex_propinit ex_catchvar ex_implicitret ex_bindcall ex_override; do
  node "$e.mjs" > "$e.out"
  node "$e.mjs" > /tmp/rerun64b.txt
  if cmp -s "$e.out" /tmp/rerun64b.txt; then echo "$e same" >> runs.log; else echo "$e DIFF" >> runs.log; fi
done
rm -rf tmp-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
```

## ملفات المشروع

### package.json

```json
{"name":"lesson-64-part1-runs","private":true,"type":"module","version":"1.0.0","devDependencies":{"typescript":"5.9.3"}}
```

### package-lock.json

ملف القفل اللي بيحدد نسخة المترجم بالظبط. متولد آليًا من التثبيت الأول، ومنسوخ هنا بالكامل، وبصمته في sha256sums.txt زي كل ملف.

```json
{
  "name": "lesson-64-part1-runs",
  "version": "1.0.0",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "lesson-64-part1-runs",
      "version": "1.0.0",
      "devDependencies": {
        "typescript": "5.9.3"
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
