import { runTsc, clean } from './tools/tsrun.mjs';
const files = {
  'util.js': "export function add(a, b) {\n  return a + b;\n}\n",
  'main.ts': "import { add } from './util.js';\nconst total: number = add(1, 2);\nconsole.log(total);\n",
};
const off = runTsc('jsoff', files, { compilerOptions: { allowJs: true, checkJs: false } });
const on = runTsc('json', files, { compilerOptions: { allowJs: true, checkJs: true } });
console.log('errors checkJs off', off.errors);
console.log('errors checkJs on', on.errors);
console.log('message has implicit', on.out.includes('implicitly has an'));
clean(off.dir); clean(on.dir);
