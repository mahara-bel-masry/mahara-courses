import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export function first(list: string[]) { return list[0].length; }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };
const off = errors(caseFile('tmp-idx-off', 'a.ts', src, { ...base, strictNullChecks: true, noUncheckedIndexedAccess: false }));
const on = errors(caseFile('tmp-idx-on', 'a.ts', src, { ...base, strictNullChecks: true, noUncheckedIndexedAccess: true }));

console.log('errors with the index access flag off ' + off);
console.log('errors with the index access flag on ' + on);
console.log('the unchecked index access caught the missing check ' + (off === 0 && on === 1));

clean('tmp-idx-off'); clean('tmp-idx-on');
