import { runTsc, clean } from './tools/tsrun.mjs';
const src = { 'main.ts': "function twice(x) {\n  return x + x;\n}\nconsole.log(twice(2));\n" };
const off = runTsc('anyoff', src, { compilerOptions: { noImplicitAny: false } });
const on = runTsc('anyon', src, { compilerOptions: { noImplicitAny: true } });
console.log('errors without implicit any check', off.errors);
console.log('errors with implicit any check', on.errors);
console.log('message has parameter', on.out.includes('implicitly has an'));
clean(off.dir); clean(on.dir);
