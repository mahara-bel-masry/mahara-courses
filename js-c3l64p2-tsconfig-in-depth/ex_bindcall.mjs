import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export function area(w: number, h: number) { return w * h; }\nexport const bad = area.call(null, 4);\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };
const off = errors(caseFile('tmp-bind-off', 'a.ts', src, { ...base, strictBindCallApply: false }));
const on = errors(caseFile('tmp-bind-on', 'a.ts', src, { ...base, strictBindCallApply: true }));

console.log('errors with the bind call flag off ' + off);
console.log('errors with the bind call flag on ' + on);
console.log('the bind flag caught the wrong argument count ' + (off === 0 && on === 1));

clean('tmp-bind-off'); clean('tmp-bind-on');
