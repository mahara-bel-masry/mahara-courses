import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export function sign(n: number) { if (n > 0) { return 1; } }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };
const off = errors(caseFile('tmp-ret-off', 'a.ts', src, { ...base, noImplicitReturns: false }));
const on = errors(caseFile('tmp-ret-on', 'a.ts', src, { ...base, noImplicitReturns: true }));

console.log('errors with the implicit return flag off ' + off);
console.log('errors with the implicit return flag on ' + on);
console.log('the return flag caught the missing return ' + (off === 0 && on === 1));

clean('tmp-ret-off'); clean('tmp-ret-on');
