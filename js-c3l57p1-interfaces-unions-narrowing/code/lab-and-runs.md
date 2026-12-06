# الدرس ٥٧ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الأول من الدرس مع الناتج بتاعه زي ما طلع من التشغيل. الدرس من مخطط الكورس، صف الواحد والستين: «TypeScript ٢: interfaces وunions وnarrowing»، وهدفه «المتدرب يوصف شكل الكائن ويضيّق النوع»، ومخرجه «interfaces وtype guards».

كل ملفات التشغيل موجودة هنا زي ما هي: ست تجارب (ex_index وex_inop وex_neverfn وex_excess وex_assert وex_optional)، ولكل تجربة ملف مصدر .mjs وملف ناتج .out بنفس الاسم، وأداة التشغيل المشتركة tools/tsrun.mjs اللي بتكتب مجلد مؤقت وتشغل المترجم وتمسح المجلد بعد ما تطبع عدد الأخطاء. ملف البصمات sha256sums.txt بيغطي المجلد كله من غير نفسه.

الحزمة دي مش فيها runs.log، والنواتج المسجلة هي ملفات .out المرفقة. الأصل ما بيتلمسش خالص: كل تجربة بتكتب مجلدها المؤقت بنفسها.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي 16 ملف من غير نفسه، والمجلد كله فيه 16 ملف.

عدد ملفات التشغيل: ست تجارب مسجلة (ex_assert, ex_excess, ex_index, ex_inop, ex_neverfn, ex_optional)، ولكل واحدة ملف مصدر وملف ناتج بنفس الاسم. أداة التشغيل المشتركة tools/tsrun.mjs مش تجربة لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأن قايمته بتتقال.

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

## ex_assert

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const no = { 'main.ts': "export {};\ntype Input = string | string[];\nfunction first(v: Input) {\n  return v.toUpperCase();\n}\nconsole.log(first(['a']));\n" };
const yes = { 'main.ts': "export {};\ntype Input = string | string[];\nfunction assertText(v: Input): asserts v is string {\n  if (Array.isArray(v)) throw new Error('list');\n}\nfunction first(v: Input) {\n  assertText(v);\n  return v.toUpperCase();\n}\nconsole.log(first('a'));\n" };
const a = runTsc('assertno', no);
const b = runTsc('assertyes', yes);
console.log('errors without assert', a.errors);
console.log('errors with assert', b.errors);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors without assert 1
errors with assert 0
```

## ex_excess

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const bad = { 'main.ts': "export interface User {\n  id: number;\n  name: string;\n}\nconst u: User = { id: 1, name: 'sara', age: 30 };\nconsole.log(u.id);\n" };
const viaVar = { 'main.ts': "export interface User {\n  id: number;\n  name: string;\n}\nconst raw = { id: 1, name: 'sara', age: 30 };\nconst u: User = raw;\nconsole.log(u.id);\n" };
const a = runTsc('excessbad', bad);
const b = runTsc('excessvar', viaVar);
console.log('errors literal excess', a.errors);
console.log('errors through variable', b.errors);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors literal excess 1
errors through variable 0
```

## ex_index

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const bad = { 'main.ts': "export interface Scores {\n  [name: string]: number;\n}\nconst s: Scores = { ali: 1, sara: 'two' };\nconsole.log(s.ali);\n" };
const good = { 'main.ts': "export interface Scores {\n  [name: string]: number;\n}\nconst s: Scores = { ali: 1, sara: 2 };\nconsole.log(s.ali);\n" };
const a = runTsc('idxbad', bad);
const b = runTsc('idxgood', good);
console.log('errors wrong value', a.errors);
console.log('errors right value', b.errors);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors wrong value 1
errors right value 0
```

## ex_inop

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const no = { 'main.ts': "export {};\ntype Shape = { r: number } | { w: number };\nfunction size(s: Shape) {\n  return s.r * 2;\n}\nconsole.log(size({ w: 2 }));\n" };
const yes = { 'main.ts': "export {};\ntype Shape = { r: number } | { w: number };\nfunction size(s: Shape) {\n  if ('r' in s) return s.r * 2;\n  return s.w * 2;\n}\nconsole.log(size({ w: 2 }));\n" };
const a = runTsc('inno', no);
const b = runTsc('inyes', yes);
console.log('errors without in check', a.errors);
console.log('errors with in check', b.errors);
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors without in check 1
errors with in check 0
```

## ex_neverfn

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const head = "export {};\ntype Level = 'low' | 'mid' | 'high';\nfunction assertNever(x: never): never {\n  throw new Error('unhandled');\n}\nfunction label(level: Level): string {\n  switch (level) {\n    case 'low': return 'l';\n    case 'mid': return 'm';\n";
const full = { 'main.ts': head + "    case 'high': return 'h';\n  }\n  return assertNever(level);\n}\nconsole.log(label('low'));\n" };
const part = { 'main.ts': head + "  }\n  return assertNever(level);\n}\nconsole.log(label('low'));\n" };
const a = runTsc('nevfull', full);
const b = runTsc('nevpart', part);
console.log('errors all cases', a.errors);
console.log('errors missing case', b.errors);
console.log('message has never', b.out.includes('never'));
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors all cases 0
errors missing case 1
message has never true
```

## ex_optional

```js
import { runTsc, clean } from './tools/tsrun.mjs';
const loose = { 'main.ts': "export interface User {\n  id: number;\n  nick?: string;\n}\nconst u: User = { id: 1, nick: undefined };\nconsole.log(u.id);\n" };
const strict = { 'main.ts': "export interface User {\n  id: number;\n  nick?: string;\n}\nconst u: User = { id: 1, nick: undefined };\nconsole.log(u.id);\n" };
const a = runTsc('optloose', loose, { compilerOptions: { exactOptionalPropertyTypes: false } });
const b = runTsc('optstrict', strict, { compilerOptions: { exactOptionalPropertyTypes: true } });
console.log('errors exact off', a.errors);
console.log('errors exact on', b.errors);
console.log('message has undefined', b.out.includes('undefined'));
clean(a.dir); clean(b.dir);
```

الناتج:

```
errors exact off 0
errors exact on 1
message has undefined true
```

## sha256sums.txt

```
10206a1ed133ae55d631fc36e6037d72f3279d0864bf9922f5ac2b67bb0a2198  ./ex_assert.mjs
794998d590fcc2e6f99eb064691631b71a98eee55d7b97980c19a989f4f14fb4  ./ex_assert.out
42b0d5dbc3fbc730e7f55382b8652d8fca78c372972ea0b6036832c82843798f  ./ex_excess.mjs
3dc7ccaecc2bf3b2ac97cf3994dedf3d06650cdd18160a8be2704c6d61827702  ./ex_excess.out
2056f993b21350943e86b7647530c850d6f9a2808506c98c6a7362fdc5e5ff3f  ./ex_index.mjs
4244f30b37fca5eae5b149ae507f4e3ec4fe7f71c7d3578be09938c673475358  ./ex_index.out
7ac6f82f0f90b951a106fa7a1f3b6fed5fb069c3e44a8be9a65d2a6297becc97  ./ex_inop.mjs
7df1e1cc54e7d61132b4d775e2fb4aa03adaf30fe13c40096811c8d061ae873b  ./ex_inop.out
5e7e7e3b2109267ffe82d6ba261f0bbd4b05a2f689a7c0d221eba495890a6fbd  ./ex_neverfn.mjs
078f8e3b60ad3977787ea2fa414a0b0082035ddf7c991c0e10d0bf4595017d56  ./ex_neverfn.out
572e0154f38dd20d4fd3b2a061b7219a9eae1e52d2fb1342fde530617477fcff  ./ex_optional.mjs
5bcd0116d2c92894c49c11b025d3b5c4fc89fd56294461577f52b10e6a9aa844  ./ex_optional.out
ae4bbf13084b3cbea685d1605e5782f8d9d79582e3fff29300f2fe83972ac065  ./package-lock.json
6e05ea682feadf7785f075859a17cf9f595009f9e132caefbb3b0501e85e946f  ./package.json
c66a401192d68845c5262d06221c92f12251b5a669a49a4a1edf9d1f120ff66d  ./regen.sh
a284c7d633c8010987a6fd0655185837d66cd9f9aeb69d9679e02b8305fc1d27  ./tools/tsrun.mjs
```
