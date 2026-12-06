import { runTsc, clean } from './tools/tsrun.mjs';
const anyv = "export {};\nfunction pick(x: any) { return x; }\nconst v = pick({ name: 'a' });\nconsole.log(v.nmae);\n";
const gen = "export {};\nfunction pick<T>(x: T): T { return x; }\nconst v = pick({ name: 'a' });\nconsole.log(v.nmae);\n";
const a = runTsc('anyv', { 'main.ts': anyv });
const b = runTsc('genv', { 'main.ts': gen });
console.log('errors with any', a.errors);
console.log('errors with generic', b.errors);
console.log('message has nmae', b.out.includes('nmae'));
clean(a.dir); clean(b.dir);
