import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export function kind(n: number): number { let r = 0; switch (n) { case 1: r = 1; case 2: r = 2; } return r; }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };

const off = errors(caseFile('tmp-fall-off', 'a.ts', src, { ...base, noFallthroughCasesInSwitch: false }));
const on = errors(caseFile('tmp-fall-on', 'a.ts', src, { ...base, noFallthroughCasesInSwitch: true }));

console.log('errors with the fallthrough flag off ' + off);
console.log('errors with the fallthrough flag on ' + on);
console.log('the flag caught the missing break ' + (off === 0 && on === 1));

clean('tmp-fall-off'); clean('tmp-fall-on');
