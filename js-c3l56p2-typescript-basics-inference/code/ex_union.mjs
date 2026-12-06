import { runTsc, clean } from './tools/tsrun.mjs';
const files = { 'main.ts': "export {};\nfunction area(shape: { kind: 'circle'; r: number } | { kind: 'box'; w: number }) {\n  return shape.r;\n}\nconsole.log(area({ kind: 'circle', r: 2 }));\n" };
const files2 = { 'main.ts': "export {};\nfunction area(shape: { kind: 'circle'; r: number } | { kind: 'box'; w: number }) {\n  if (shape.kind === 'circle') return shape.r;\n  return shape.w;\n}\nconsole.log(area({ kind: 'box', w: 2 }));\n" };
const a = runTsc('unionno', files);
const b = runTsc('unionyes', files2);
console.log('errors without narrowing', a.errors);
console.log('errors with narrowing', b.errors);
clean(a.dir); clean(b.dir);
