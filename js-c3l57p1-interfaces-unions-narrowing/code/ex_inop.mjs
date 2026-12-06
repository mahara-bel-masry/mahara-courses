import { runTsc, clean } from './tools/tsrun.mjs';
const no = { 'main.ts': "export {};\ntype Shape = { r: number } | { w: number };\nfunction size(s: Shape) {\n  return s.r * 2;\n}\nconsole.log(size({ w: 2 }));\n" };
const yes = { 'main.ts': "export {};\ntype Shape = { r: number } | { w: number };\nfunction size(s: Shape) {\n  if ('r' in s) return s.r * 2;\n  return s.w * 2;\n}\nconsole.log(size({ w: 2 }));\n" };
const a = runTsc('inno', no);
const b = runTsc('inyes', yes);
console.log('errors without in check', a.errors);
console.log('errors with in check', b.errors);
clean(a.dir); clean(b.dir);
