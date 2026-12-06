import { runTsc, clean } from './tools/tsrun.mjs';
const loose = "export {};\nfunction pair(a: any, b: any): any[] { return [a, b]; }\nconst p = pair('x', 2);\nconst n: number = p[0];\nconsole.log(n);\n";
const gen = "export {};\nfunction pair<A, B>(a: A, b: B): [A, B] { return [a, b]; }\nconst p = pair('x', 2);\nconst n: number = p[0];\nconsole.log(n);\n";
const a = runTsc('pairloose', { 'main.ts': loose });
const b = runTsc('pairgen', { 'main.ts': gen });
console.log('errors loose pair', a.errors);
console.log('errors generic pair', b.errors);
console.log('message has string', b.out.includes('string'));
clean(a.dir); clean(b.dir);
