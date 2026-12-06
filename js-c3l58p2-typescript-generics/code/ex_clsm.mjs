import { runTsc, clean } from './tools/tsrun.mjs';
const gen = "export {};\nclass Stack<T> { items: T[] = []; push(v: T) { this.items.push(v); } pop(): T | undefined { return this.items.pop(); } }\nconst s = new Stack<number>();\ns.push(1);\nconst t: string = s.pop();\nconsole.log(t);\n";
const anyv = "export {};\nclass Stack { items: any[] = []; push(v: any) { this.items.push(v); } pop(): any { return this.items.pop(); } }\nconst s = new Stack();\ns.push(1);\nconst t: string = s.pop();\nconsole.log(t);\n";
const a = runTsc('clgen', { 'main.ts': gen });
const b = runTsc('clany', { 'main.ts': anyv });
console.log('errors generic class', a.errors);
console.log('errors any class', b.errors);
console.log('message has undefined', a.out.includes('undefined'));
clean(a.dir); clean(b.dir);
