import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export function twice(x) { return x + x; }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };

const off = errors(caseFile('tmp-any-off', 'a.ts', src, { ...base, noImplicitAny: false }));
const on = errors(caseFile('tmp-any-on', 'a.ts', src, { ...base, noImplicitAny: true }));

console.log('errors with the implicit any flag off ' + off);
console.log('errors with the implicit any flag on ' + on);
console.log('the flag caught the untyped parameter ' + (off === 0 && on === 1));

clean('tmp-any-off'); clean('tmp-any-on');
