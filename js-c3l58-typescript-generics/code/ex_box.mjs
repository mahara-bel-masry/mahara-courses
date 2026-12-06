import { runTsc, clean } from './tools/tsrun.mjs';
const gen = "export {};\nclass Box<T> { constructor(public value: T) {} }\nconst b = new Box(1);\nconsole.log(b.value.toUpperCase());\n";
const anyb = "export {};\nclass Box { constructor(public value: any) {} }\nconst b = new Box(1);\nconsole.log(b.value.toUpperCase());\n";
const a = runTsc('boxgen', { 'main.ts': gen });
const b = runTsc('boxany', { 'main.ts': anyb });
console.log('errors generic box', a.errors);
console.log('errors any box', b.errors);
console.log('message has toUpperCase', a.out.includes('toUpperCase'));
clean(a.dir); clean(b.dir);
