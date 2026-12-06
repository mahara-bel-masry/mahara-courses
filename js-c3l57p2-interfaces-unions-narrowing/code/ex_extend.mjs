import { runTsc, clean } from './tools/tsrun.mjs';
const head = "export {};\ninterface Base { id: string }\ninterface User extends Base { name: string }\n";
const a = runTsc('extshort', { 'main.ts': head + "const u: User = { id: '1' };\nconsole.log(u.id);\n" });
const b = runTsc('extfull', { 'main.ts': head + "const u: User = { id: '1', name: 'a' };\nconsole.log(u.id);\n" });
console.log('errors missing field', a.errors);
console.log('errors complete object', b.errors);
console.log('message has name', a.out.includes('name'));
clean(a.dir); clean(b.dir);
