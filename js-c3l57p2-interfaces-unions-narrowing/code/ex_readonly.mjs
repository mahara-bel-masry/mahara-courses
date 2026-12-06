import { runTsc, clean } from './tools/tsrun.mjs';
const base = "export {};\ntype Item = { name: string; qty: number };\n";
const a = runTsc('rofree', { 'main.ts': base + "const it: Item = { name: 'a', qty: 1 };\nit.qty = 2;\nconsole.log(it.qty);\n" });
const b = runTsc('rolock', { 'main.ts': base + "type Locked = { readonly name: string; readonly qty: number };\nconst it: Locked = { name: 'a', qty: 1 };\nit.qty = 2;\nconsole.log(it.qty);\n" });
console.log('errors without readonly', a.errors);
console.log('errors with readonly', b.errors);
console.log('message has readonly', b.out.includes('read-only'));
clean(a.dir); clean(b.dir);
