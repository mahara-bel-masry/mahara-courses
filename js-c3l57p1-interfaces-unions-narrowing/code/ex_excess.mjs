import { runTsc, clean } from './tools/tsrun.mjs';
const bad = { 'main.ts': "export interface User {\n  id: number;\n  name: string;\n}\nconst u: User = { id: 1, name: 'sara', age: 30 };\nconsole.log(u.id);\n" };
const viaVar = { 'main.ts': "export interface User {\n  id: number;\n  name: string;\n}\nconst raw = { id: 1, name: 'sara', age: 30 };\nconst u: User = raw;\nconsole.log(u.id);\n" };
const a = runTsc('excessbad', bad);
const b = runTsc('excessvar', viaVar);
console.log('errors literal excess', a.errors);
console.log('errors through variable', b.errors);
clean(a.dir); clean(b.dir);
