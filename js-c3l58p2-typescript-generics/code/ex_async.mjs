import { runTsc, clean } from './tools/tsrun.mjs';
const gen = "export {};\nasync function load<T>(url: string, parse: (s: string) => T): Promise<T> { const r = await fetch(url); return parse(await r.text()); }\nload('u', (s) => Number(s)).then((v) => v.toUpperCase());\n";
const loose = "export {};\nasync function load(url: string, parse: any): Promise<any> { const r = await fetch(url); return parse(await r.text()); }\nload('u', (s: any) => Number(s)).then((v: any) => v.toUpperCase());\n";
const a = runTsc('asgen', { 'main.ts': gen });
const b = runTsc('asloose', { 'main.ts': loose });
console.log('errors generic async', a.errors);
console.log('errors loose async', b.errors);
console.log('message has toUpperCase', a.out.includes('toUpperCase'));
clean(a.dir); clean(b.dir);
