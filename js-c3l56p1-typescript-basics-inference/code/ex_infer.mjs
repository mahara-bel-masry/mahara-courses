import { runTsc, clean } from './tools/tsrun.mjs';
const a = runTsc('inflet', { 'main.ts': "export {};\nlet status = 'open';\nstatus = 'closed';\nconsole.log(status);\n" });
const b = runTsc('infconst', { 'main.ts': "export {};\nconst status = 'open';\nconst copy: 'closed' = status;\nconsole.log(copy);\n" });
console.log('let errors', a.errors);
console.log('const errors', b.errors);
console.log('let exit', a.code);
clean(a.dir); clean(b.dir);
