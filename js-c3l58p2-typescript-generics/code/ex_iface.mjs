import { runTsc, clean } from './tools/tsrun.mjs';
const gen = "export {};\ninterface Store<T> { get(k: string): T; put(k: string, v: T): void }\nconst s: Store<number> = { get: () => 1, put: (k, v) => {} };\nconst t: string = s.get('a');\nconsole.log(t);\n";
const anyv = "export {};\ninterface Store { get(k: string): any; put(k: string, v: any): void }\nconst s: Store = { get: () => 1, put: (k, v) => {} };\nconst t: string = s.get('a');\nconsole.log(t);\n";
const a = runTsc('ifgen', { 'main.ts': gen });
const b = runTsc('ifany', { 'main.ts': anyv });
console.log('errors generic interface', a.errors);
console.log('errors any interface', b.errors);
console.log('message has number', a.out.includes('number'));
clean(a.dir); clean(b.dir);
