import { runTsc, clean } from './tools/tsrun.mjs';
const loose = "export {};\nfunction get(o: any, k: string): any { return o[k]; }\nconst row = { title: 'a', size: 2 };\nconsole.log(get(row, 'titel'));\n";
const keyed = "export {};\nfunction get<T, K extends keyof T>(o: T, k: K): T[K] { return o[k]; }\nconst row = { title: 'a', size: 2 };\nconsole.log(get(row, 'titel'));\n";
const a = runTsc('kloose', { 'main.ts': loose });
const b = runTsc('kkeyed', { 'main.ts': keyed });
console.log('errors with any key', a.errors);
console.log('errors with keyof', b.errors);
console.log('message has titel', b.out.includes('titel'));
clean(a.dir); clean(b.dir);
