import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export class Box { value: number; }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };
const off = errors(caseFile('tmp-prop-off', 'a.ts', src, { ...base, strictNullChecks: true }));
const on = errors(caseFile('tmp-prop-on', 'a.ts', src, { ...base, strictNullChecks: true, strictPropertyInitialization: true }));

console.log('errors with the property init flag off ' + off);
console.log('errors with the property init flag on ' + on);
console.log('the property init flag caught the missing assignment ' + (off === 0 && on === 1));

clean('tmp-prop-off'); clean('tmp-prop-on');
