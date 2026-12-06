import { runTsc, clean } from './tools/tsrun.mjs';
const files = { 'main.ts': "export {};\ntype Event = { type: 'click'; x: number } | { type: 'key'; code: string };\nconst e: Event = { type: 'click', code: 'a' };\nconsole.log(e);\n" };
const files2 = { 'main.ts': "export {};\ntype Event = { type: 'click'; x: number } | { type: 'key'; code: string };\nconst e: Event = { type: 'click', x: 4 };\nconsole.log(e);\n" };
const a = runTsc('discbad', files);
const b = runTsc('discgood', files2);
console.log('errors wrong member', a.errors);
console.log('errors right member', b.errors);
clean(a.dir); clean(b.dir);
