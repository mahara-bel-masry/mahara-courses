import { runTsc, clean } from './tools/tsrun.mjs';
const src = { 'main.ts': "let title: string = null;\nconsole.log(title);\n" };
const off = runTsc('strictoff', src, { compilerOptions: { strictNullChecks: false } });
const on = runTsc('stricton', src, { compilerOptions: { strictNullChecks: true } });
console.log('errors without null check', off.errors);
console.log('errors with null check', on.errors);
console.log('message has null', on.out.includes('null'));
clean(off.dir); clean(on.dir);
