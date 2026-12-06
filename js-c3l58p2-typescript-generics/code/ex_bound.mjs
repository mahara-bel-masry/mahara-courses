import { runTsc, clean } from './tools/tsrun.mjs';
const narrow = "export {};\nfunction sum<T extends number>(xs: T[]): number { return xs.reduce((a, b) => a + b, 0); }\nconsole.log(sum(['a', 'b']));\n";
const wide = "export {};\nfunction sum<T>(xs: T[]): number { return xs.reduce((a: any, b: any) => a + b, 0); }\nconsole.log(sum(['a', 'b']));\n";
const a = runTsc('bnarrow', { 'main.ts': narrow });
const b = runTsc('bwide', { 'main.ts': wide });
console.log('errors bounded', a.errors);
console.log('errors unbounded', b.errors);
console.log('message has number', a.out.includes('number'));
clean(a.dir); clean(b.dir);
