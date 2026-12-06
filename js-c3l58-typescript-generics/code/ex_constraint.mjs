import { runTsc, clean } from './tools/tsrun.mjs';
const loose = "export {};\nfunction idOf<T>(x: T) { return x.id; }\nconsole.log(idOf({ id: '1' }));\n";
const bound = "export {};\nfunction idOf<T extends { id: string }>(x: T): string { return x.id; }\nconsole.log(idOf({ id: '1' }));\n";
const a = runTsc('cloose', { 'main.ts': loose });
const b = runTsc('cbound', { 'main.ts': bound });
console.log('errors without constraint', a.errors);
console.log('errors with constraint', b.errors);
console.log('message has id', a.out.includes("'id'"));
clean(a.dir); clean(b.dir);
