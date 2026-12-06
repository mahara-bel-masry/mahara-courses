import { runTsc, clean } from './tools/tsrun.mjs';
const ro = { 'main.ts': "export {};\nconst ids: readonly number[] = [1, 2];\nids.push(3);\nconsole.log(ids.length);\n" };
const rw = { 'main.ts': "export {};\nconst ids: number[] = [1, 2];\nids.push(3);\nconsole.log(ids.length);\n" };
const a = runTsc('roerr', ro);
const b = runTsc('rwok', rw);
console.log('errors readonly push', a.errors);
console.log('errors plain push', b.errors);
clean(a.dir); clean(b.dir);
