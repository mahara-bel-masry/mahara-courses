import { caseFile, errors, clean } from './tools/flag.mjs';

const src = "export function read(e: unknown) { try { JSON.parse(String(e)); } catch (err) { return err.message; } }\n";
const base = { target: 'ES2022', module: 'ESNext', skipLibCheck: true, noEmit: true };
const off = errors(caseFile('tmp-catch-off', 'a.ts', src, { ...base, useUnknownInCatchVariables: false }));
const on = errors(caseFile('tmp-catch-on', 'a.ts', src, { ...base, useUnknownInCatchVariables: true }));

console.log('errors with the catch variable flag off ' + off);
console.log('errors with the catch variable flag on ' + on);
console.log('the catch flag caught the untyped error ' + (off === 0 && on === 1));

clean('tmp-catch-off'); clean('tmp-catch-on');
