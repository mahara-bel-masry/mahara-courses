import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "type Handler = (x: string | number) => void;\nconst narrow = (x: string) => { void x; };\nexport const h: Handler = narrow;\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };

const off = errors(caseFile('tmp-var-off', 'a.ts', src, { ...base, strictFunctionTypes: false }));
const on = errors(caseFile('tmp-var-on', 'a.ts', src, { ...base, strictFunctionTypes: true }));

console.log('errors with the function variance flag off ' + off);
console.log('errors with the function variance flag on ' + on);
console.log('the flag caught the narrow handler ' + (off === 0 && on === 1));

clean('tmp-var-off'); clean('tmp-var-on');
