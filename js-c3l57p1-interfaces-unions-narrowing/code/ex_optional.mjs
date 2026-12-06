import { runTsc, clean } from './tools/tsrun.mjs';
const loose = { 'main.ts': "export interface User {\n  id: number;\n  nick?: string;\n}\nconst u: User = { id: 1, nick: undefined };\nconsole.log(u.id);\n" };
const strict = { 'main.ts': "export interface User {\n  id: number;\n  nick?: string;\n}\nconst u: User = { id: 1, nick: undefined };\nconsole.log(u.id);\n" };
const a = runTsc('optloose', loose, { compilerOptions: { exactOptionalPropertyTypes: false } });
const b = runTsc('optstrict', strict, { compilerOptions: { exactOptionalPropertyTypes: true } });
console.log('errors exact off', a.errors);
console.log('errors exact on', b.errors);
console.log('message has undefined', b.out.includes('undefined'));
clean(a.dir); clean(b.dir);
