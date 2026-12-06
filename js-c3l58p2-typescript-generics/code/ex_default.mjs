import { runTsc, clean } from './tools/tsrun.mjs';
const nodef = "export {};\ntype Box<T> = { value: T };\nconst b: Box = { value: 1 };\nconsole.log(b.value);\n";
const def = "export {};\ntype Box<T = string> = { value: T };\nconst b: Box = { value: 'a' };\nconsole.log(b.value);\n";
const a = runTsc('defnone', { 'main.ts': nodef });
const b = runTsc('defyes', { 'main.ts': def });
console.log('errors without default', a.errors);
console.log('errors with default', b.errors);
console.log('message has generic', a.out.includes('type argument'));
clean(a.dir); clean(b.dir);
