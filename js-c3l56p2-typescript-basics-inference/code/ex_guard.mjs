import { runTsc, clean } from './tools/tsrun.mjs';
const guard = "export {};\ntype Input = string | string[];\nfunction isList(v: Input): v is string[] {\n  return Array.isArray(v);\n}\nfunction upperAll(v: Input) {\n  if (isList(v)) return v.map((s) => s.toUpperCase());\n  return [v.toUpperCase()];\n}\nconsole.log(upperAll('a'));\n";
const noguard = "export {};\ntype Input = string | string[];\nfunction upperAll(v: Input) {\n  return v.map((s) => s.toUpperCase());\n}\nconsole.log(upperAll('a'));\n";
const a = runTsc('guardyes', { 'main.ts': guard });
const b = runTsc('guardno', { 'main.ts': noguard });
console.log('errors with guard', a.errors);
console.log('errors without guard', b.errors);
console.log('message has map', b.out.includes('map'));
clean(a.dir); clean(b.dir);
