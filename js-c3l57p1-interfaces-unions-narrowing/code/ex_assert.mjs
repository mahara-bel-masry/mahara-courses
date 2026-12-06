import { runTsc, clean } from './tools/tsrun.mjs';
const no = { 'main.ts': "export {};\ntype Input = string | string[];\nfunction first(v: Input) {\n  return v.toUpperCase();\n}\nconsole.log(first(['a']));\n" };
const yes = { 'main.ts': "export {};\ntype Input = string | string[];\nfunction assertText(v: Input): asserts v is string {\n  if (Array.isArray(v)) throw new Error('list');\n}\nfunction first(v: Input) {\n  assertText(v);\n  return v.toUpperCase();\n}\nconsole.log(first('a'));\n" };
const a = runTsc('assertno', no);
const b = runTsc('assertyes', yes);
console.log('errors without assert', a.errors);
console.log('errors with assert', b.errors);
clean(a.dir); clean(b.dir);
