import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "type User = { name: string };\nexport function show(u: User | null): string { return u.name; }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };

const off = errors(caseFile('tmp-null-off', 'a.ts', src, { ...base, strictNullChecks: false }));
const on = errors(caseFile('tmp-null-on', 'a.ts', src, { ...base, strictNullChecks: true }));

console.log('errors with the null check off ' + off);
console.log('errors with the null check on ' + on);
console.log('the null check caught the missing guard ' + (off === 0 && on === 1));

clean('tmp-null-off'); clean('tmp-null-on');
