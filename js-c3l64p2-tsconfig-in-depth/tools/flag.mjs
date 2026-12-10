import fs from 'node:fs';
import { spawnSync } from 'node:child_process';

export const TSC = 'node_modules/typescript/bin/tsc';

export function caseFile(dir, file, src, cfg) {
  fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(`${dir}/src`, { recursive: true });
  fs.writeFileSync(`${dir}/src/${file}`, src);
  fs.writeFileSync(`${dir}/tsconfig.json`, JSON.stringify({ compilerOptions: cfg, include: ['src'] }, null, 2) + '\n');
  return dir;
}

export function errors(dir) {
  const r = spawnSync('node', [TSC, '-p', dir], { encoding: 'utf8' });
  const out = (r.stdout || '') + (r.stderr || '');
  return (out.match(/error TS/g) || []).length;
}

export function clean(dir) { fs.rmSync(dir, { recursive: true, force: true }); }
