import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export function total(x: number): number { const hidden = 2; return x; }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };

const off = errors(caseFile('tmp-un-off', 'a.ts', src, { ...base, noUnusedLocals: false }));
const on = errors(caseFile('tmp-un-on', 'a.ts', src, { ...base, noUnusedLocals: true }));

console.log('errors with the unused local flag off ' + off);
console.log('errors with the unused local flag on ' + on);
console.log('the flag caught the unused local ' + (off === 0 && on === 1));

clean('tmp-un-off'); clean('tmp-un-on');
