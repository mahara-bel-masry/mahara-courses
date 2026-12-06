import { runTsc, clean } from './tools/tsrun.mjs';
const dup = "export {};\nfunction firstText(items: string[]): string { return items[0]; }\nconsole.log(firstText([1, 2]));\n";
const gen = "export {};\nfunction first<T>(items: T[]): T { return items[0]; }\nconsole.log(first([1, 2]));\n";
const a = runTsc('rdup', { 'main.ts': dup });
const b = runTsc('rgen', { 'main.ts': gen });
console.log('errors fixed type', a.errors);
console.log('errors generic', b.errors);
console.log('message has number', a.out.includes('number'));
clean(a.dir); clean(b.dir);
