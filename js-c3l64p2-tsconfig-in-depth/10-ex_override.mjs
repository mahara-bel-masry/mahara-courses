import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export class Base { run() { return 1; } }\nexport class Child extends Base { run() { return 2; } }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };
const off = errors(caseFile('tmp-over-off', 'a.ts', src, { ...base, noImplicitOverride: false }));
const on = errors(caseFile('tmp-over-on', 'a.ts', src, { ...base, noImplicitOverride: true }));

console.log('errors with the override flag off ' + off);
console.log('errors with the override flag on ' + on);
console.log('the override flag caught the missing keyword ' + (off === 0 && on === 1));

clean('tmp-over-off'); clean('tmp-over-on');
