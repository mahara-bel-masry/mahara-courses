import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "type Opts = { size?: number };\nexport const o: Opts = { size: undefined };\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true, strictNullChecks: true };

const off = errors(caseFile('tmp-ex-off', 'a.ts', src, { ...base, exactOptionalPropertyTypes: false }));
const on = errors(caseFile('tmp-ex-on', 'a.ts', src, { ...base, exactOptionalPropertyTypes: true }));

console.log('errors with the exact optional flag off ' + off);
console.log('errors with the exact optional flag on ' + on);
console.log('the flag caught the explicit undefined ' + (off === 0 && on === 1));

clean('tmp-ex-off'); clean('tmp-ex-on');
