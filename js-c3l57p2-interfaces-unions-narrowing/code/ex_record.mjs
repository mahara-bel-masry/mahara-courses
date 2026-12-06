import { runTsc, clean } from './tools/tsrun.mjs';
const head = "export {};\ntype Mode = 'a' | 'b' | 'c';\n";
const a = runTsc('recmiss', { 'main.ts': head + "const m: Record<Mode, number> = { a: 1, b: 2 };\nconsole.log(m.a);\n" });
const b = runTsc('recfull', { 'main.ts': head + "const m: Record<Mode, number> = { a: 1, b: 2, c: 3 };\nconsole.log(m.a);\n" });
console.log('errors missing key', a.errors);
console.log('errors all keys', b.errors);
console.log('message has missing', a.out.includes('missing'));
clean(a.dir); clean(b.dir);
