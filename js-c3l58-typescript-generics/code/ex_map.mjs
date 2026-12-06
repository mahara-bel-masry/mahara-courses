import { runTsc, clean } from './tools/tsrun.mjs';
const loose = "export {};\nfunction mapAll(items: any[], f: any): any[] { return items.map(f); }\nconst out: string[] = mapAll([1, 2], (n: number) => n * 2);\nconsole.log(out.join(','));\n";
const gen = "export {};\nfunction mapAll<T, R>(items: T[], f: (x: T) => R): R[] { return items.map(f); }\nconst out: string[] = mapAll([1, 2], (n: number) => n * 2);\nconsole.log(out.join(','));\n";
const a = runTsc('mloose', { 'main.ts': loose });
const b = runTsc('mgen', { 'main.ts': gen });
console.log('errors loose map', a.errors);
console.log('errors generic map', b.errors);
console.log('message has number', b.out.includes('number'));
clean(a.dir); clean(b.dir);
