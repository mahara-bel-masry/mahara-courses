import { runTsc, clean } from './tools/tsrun.mjs';
const without = `export {};
type Route = \`/users/\${string}\`;
const raw: string = '/user/42';
const r: Route = raw;
console.log(r);`;
const after = `export {};
type Route = \`/users/\${string}\`;
function isRoute(x: string): x is Route { return x.startsWith('/users/'); }
const raw: string = '/user/42';
if (!isRoute(raw)) { throw new Error('bad route'); }
const r: Route = raw;
console.log(r);`;
const a = runTsc('boundnone', { 'main.ts': without });
const b = runTsc('boundcheck', { 'main.ts': after });
console.log('errors without a check', a.errors);
console.log('errors after the check', b.errors);
console.log('the check narrowed the value', a.errors === 1 && b.errors === 0);
clean(a.dir); clean(b.dir);
