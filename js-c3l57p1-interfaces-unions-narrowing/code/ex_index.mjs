import { runTsc, clean } from './tools/tsrun.mjs';
const bad = { 'main.ts': "export interface Scores {\n  [name: string]: number;\n}\nconst s: Scores = { ali: 1, sara: 'two' };\nconsole.log(s.ali);\n" };
const good = { 'main.ts': "export interface Scores {\n  [name: string]: number;\n}\nconst s: Scores = { ali: 1, sara: 2 };\nconsole.log(s.ali);\n" };
const a = runTsc('idxbad', bad);
const b = runTsc('idxgood', good);
console.log('errors wrong value', a.errors);
console.log('errors right value', b.errors);
clean(a.dir); clean(b.dir);
